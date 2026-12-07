#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
quark_share_loop.py — 用 goquark 把夸克分享链接“循环转存 → 下载 → 删除”落地到本地。

背景
----
goquark（https://github.com/ButterFuture/GoQuark）本身只提供：
  login / logout / device / whoami / ls / download / downloads / tui / mcp / update
其中 download 只接受“自己网盘里的路径或 fid”，**不接受分享链接**，CLI/MCP 也
没有“转存(share save)”和“删除(delete)”命令。因此：

  1) 直接下载分享链接：不可行（本脚本的 --direct-probe 会用事实再次验证）。
  2) 可行路径：用夸克 PC Web 的 HTTP API（复用 goquark 已登录的 cookie 与设备
     参数）把分享内容逐文件夹转存到自己的网盘，再用 goquark download 下载，
     下载完成后删除网盘中的副本，并重复该过程直到全部内容下载完成。

本脚本默认走路径 2。所有“删除”操作都只删除本脚本本次转存出来的顶层节点，
有 --max-cycles / --keep-cloud-copy / --dry-run 等保护开关。

用法示例
--------
  # 0. 先确认 goquark 已登录（本脚本复用其登录态，不另行登录）
  goquark whoami

  # 1. 验证直下不可行（只读探测，不会转存/删除任何东西）
  ./quark_share_loop.py --direct-probe --yes 'https://pan.quark.cn/s/xxxxxxx'

  # 2. 先试运行：打印将转存/下载/删除什么，不产生任何副作用
  ./quark_share_loop.py --dry-run 'https://pan.quark.cn/s/xxxxxxx#/list/share'

  # 3. 真正执行（逐文件夹：转存 → goquark 下载 → 删除 → 重复）
  ./quark_share_loop.py --out ./downloads 'https://pan.quark.cn/s/xxxxxxx'

  # 4. 带提取码 / 限制循环次数 / 失败时保留云盘副本便于排查
  ./quark_share_loop.py --passcode 1234 --max-cycles 5 --keep-cloud-copy-on-error \
      --out ./downloads 'https://pan.quark.cn/s/xxxxxxx?pwd=1234'

依赖：Python 3.8+，requests（或 httpx），goquark 可执行文件（默认 /usr/bin/goquark）。
许可证：本脚本为独立实现，非 GoQuark 项目的一部分；使用前请阅读夸克网盘服务条款。
"""

from __future__ import annotations

import argparse
import json
import logging
import os
import re
import shlex
import shutil
import subprocess
import sys
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Sequence, Tuple
from urllib.parse import parse_qs, unquote, urlparse

try:
    import requests  # type: ignore
except ImportError:  # pragma: no cover
    requests = None  # type: ignore

LOG = logging.getLogger("quark_share_loop")

# ---------------------------------------------------------------------------
# 常量：与 GoQuark 内部 API 约定保持一致
# ---------------------------------------------------------------------------
DRIVE_BASE = "https://drive-pc.quark.cn/1/clouddrive"   # GoQuark client.DriveDomain
PAN_DOMAIN = "https://pan.quark.cn"                     # GoQuark client.PanDomain
DEFAULT_CONFIG = "~/.config/goquark/config.json"
DEFAULT_GOQUARK = "/usr/bin/goquark"
SESSION_UA = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/112.0.5615.165 Electron/24.1.3.8 Safari/537.36 "
    "Channel/pckk_information_ch"
)
CLIENT_VERSION = "3.24.0"  # GoQuark device.ClientVersion

AUTH_ERROR_CODES = {31001, 31004, 20002}
FATAL_SHARE_CODES = {
    41010: "违规内容",
    41012: "分享已取消",
    41008: "需要提取码",
    41007: "提取码错误",
    41009: "提取码错误",
    24000: "提取码不正确",
    24001: "链接已失效",
}


class QuarkError(RuntimeError):
    """API / 业务错误。"""


class AuthExpired(QuarkError):
    """登录态失效，需要 goquark login。"""


class FatalShareError(QuarkError):
    """分享本身不可恢复（失效/提取码错误/违规等），不要重试。"""


# ---------------------------------------------------------------------------
# 工具函数（纯函数，便于单测）
# ---------------------------------------------------------------------------
def parse_share_url(url: str, passcode: str = "") -> Tuple[str, str, str]:
    """从分享链接解析 pwd_id / passcode / 进入的 pdir_fid。

    支持：
      https://pan.quark.cn/s/abc123
      https://pan.quark.cn/s/abc123?pwd=1234#/list/share
      https://pan.quark.cn/s/abc123#/list/share/fid-文件名?...
    其中片断里的 {32位fid}-{文件名} 表示从某个子文件夹进入分享。
    """
    pwd_match = re.search(r"/s/([A-Za-z0-9_-]+)", url)
    if not pwd_match:
        raise QuarkError("无法从链接解析 pwd_id，请确认是 https://pan.quark.cn/s/xxxx 形式的分享链接")
    pwd_id = pwd_match.group(1)

    qs = parse_qs(urlparse(url).query)
    code = passcode or (qs.get("pwd", [""])[0])
    frag = unquote(urlparse(url).fragment or "")
    pdir_fid = "0"
    # 形如 /list/share/<fid>-<name>/<fid>-<name> 或 ?fid-...；取最后一个 32 位 fid
    fids = re.findall(r"/([0-9a-fA-F]{32})(?:-|/|\?|$)", frag) or re.findall(
        r"([0-9a-fA-F]{32})-[^/]+", frag
    )
    if fids:
        pdir_fid = fids[-1]
    return pwd_id, code, pdir_fid


def safe_component(name: str, fallback: str = "unnamed") -> str:
    """把网盘返回的文件名清洗成安全的本地路径分量（逐个分量清洗）。"""
    name = (name or "").strip().replace("\x00", "")
    name = re.sub(r'[\\/:*?"<>|]+', "_", name)
    name = re.sub(r"\s+", " ", name).strip(" .")
    return name[:120] or fallback


def is_auth_payload(payload: Dict[str, Any]) -> bool:
    code = payload.get("code")
    if isinstance(code, int) and code in AUTH_ERROR_CODES:
        return True
    sc = str(payload.get("code", ""))
    if sc in {"NO_AUTH", "AUTH_ERROR", "31001", "31004", "20002"} or sc.startswith("AUTH_ERROR"):
        return True
    msg = str(payload.get("message", ""))
    return "重新登录" in msg or "not login" in msg.lower() or "登录已失效" in msg


def fatal_message(payload: Dict[str, Any]) -> Optional[str]:
    code = payload.get("code")
    try:
        c = int(code)
    except (TypeError, ValueError):
        c = -1
    if c in FATAL_SHARE_CODES:
        return f"{c}: {FATAL_SHARE_CODES[c]} ({payload.get('message', '')})"
    msg = str(payload.get("message", ""))
    if "失效" in msg or "取消" in msg or "提取码" in msg:
        return f"{c}: {msg}"
    return None


def as_dict(v: Any) -> Dict[str, Any]:
    return v if isinstance(v, dict) else {}


def as_list(v: Any) -> List[Any]:
    return v if isinstance(v, list) else []


# ---------------------------------------------------------------------------
# 配置与鉴权：直接复用 goquark 的登录态与设备参数
# ---------------------------------------------------------------------------
@dataclass
class GoQuarkConfig:
    path: Path
    raw: Dict[str, Any]
    device: Dict[str, Any]
    cookies: Dict[str, str]
    goquark_bin: str
    download_dir: str

    @classmethod
    def load(cls, path: str, goquark_bin: str) -> "GoQuarkConfig":
        p = Path(os.path.expanduser(path))
        if not p.is_file():
            raise QuarkError(f"找不到 goquark 配置：{p}（请先运行 goquark login）")
        raw = json.loads(p.read_text(encoding="utf-8"))
        cookies = {k: str(v) for k, v in as_dict(as_dict(raw.get("session")).get("cookies")).items() if v}
        if not cookies:
            raise QuarkError(f"goquark 配置里没有登录 cookie：{p}（请重新 goquark login）")
        device = as_dict(raw.get("device"))
        dl_dir = str(raw.get("download_dir") or "")
        return cls(path=p, raw=raw, device=device, cookies=cookies,
                   goquark_bin=goquark_bin, download_dir=dl_dir)

    @property
    def cookie_header(self) -> str:
        return "; ".join(f"{k}={v}" for k, v in self.cookies.items())

    def common_params(self, host: str) -> Dict[str, str]:
        """复刻 GoQuark client.Client.withCommonParams 的业务参数。"""
        q: Dict[str, str] = {"pr": "ucpro", "fr": "pc", "uc_param_str": ""}
        platform = str(self.device.get("platform") or "darwin")
        q["sys"] = platform
        if host == "drive-pc.quark.cn" and self.device.get("device_name"):
            q["mi"] = str(self.device["device_name"])
        q["ve"] = CLIENT_VERSION
        if self.device.get("login_ut"):
            q["ut"] = str(self.device["login_ut"])
        elif self.device.get("uc_guid"):
            q["ut"] = str(self.device["uc_guid"])
        if self.device.get("wsguid"):
            q["guid"] = str(self.device["wsguid"])
        return q

    def headers(self, host: str) -> Dict[str, str]:
        site = "same-origin" if host == "pan.quark.cn" else "same-site"
        return {
            "User-Agent": SESSION_UA,
            "Accept": "application/json, text/plain, */*",
            "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8",
            "Content-Type": "application/json",
            "Origin": PAN_DOMAIN,
            "Referer": PAN_DOMAIN + "/",
            "Sec-CH-UA": '"Chromium";v="112", "Google Chrome";v="112", "Not:A-Brand";v="99"',
            "Sec-CH-UA-Mobile": "?0",
            "Sec-CH-UA-Platform": '"macOS"',
            "Sec-Fetch-Dest": "empty",
            "Sec-Fetch-Mode": "cors",
            "Sec-Fetch-Site": site,
            "Cookie": self.cookie_header,
        }


# ---------------------------------------------------------------------------
# 夸克 PC Web API 客户端（只用到分享/列目录/删除/任务轮询）
# ---------------------------------------------------------------------------
@dataclass
class QuarkClient:
    cfg: GoQuarkConfig
    session: Any = None
    timeout: float = 30.0
    retries: int = 3

    def __post_init__(self) -> None:
        if requests is None:  # pragma: no cover
            raise QuarkError("缺少依赖 requests：pip install requests")
        self.session = requests.Session()

    def _request(self, method: str, url: str, *, params: Optional[Dict[str, Any]] = None,
                 body: Optional[Dict[str, Any]] = None, allow_auth_retry: bool = True) -> Dict[str, Any]:
        host = urlparse(url).hostname or ""
        merged = self.cfg.common_params(host)
        if params:
            merged.update({k: v for k, v in params.items() if v is not None})
        headers = self.cfg.headers(host)
        last_error: Optional[Exception] = None
        for attempt in range(self.retries):
            try:
                resp = self.session.request(
                    method, url, params=merged, json=body, headers=headers, timeout=self.timeout
                )
                # 与 GoQuark 一致：把 Set-Cookie 合并回本地配置，延长登录态
                if resp.cookies:
                    changed = False
                    for k, v in resp.cookies.get_dict().items():
                        if self.cfg.cookies.get(k) != v:
                            self.cfg.cookies[k] = v
                            changed = True
                    if changed:
                        self.cfg.raw.setdefault("session", {}).setdefault("cookies", {}).update(self.cfg.cookies)
                        try:
                            self.cfg.path.write_text(
                                json.dumps(self.cfg.raw, ensure_ascii=False, indent=2), encoding="utf-8"
                            )
                            os.chmod(self.cfg.path, 0o600)
                        except OSError as exc:  # 配置只读时忽略，内存里仍生效
                            LOG.debug("无法回写 cookie 到配置：%s", exc)
                if resp.status_code in (401, 403):
                    raise AuthExpired(f"HTTP {resp.status_code}：登录态失效，请运行 goquark login")
                ctype = resp.headers.get("Content-Type", "")
                if "text/html" in ctype.lower():
                    raise AuthExpired("服务端返回 HTML（登录态可能已失效），请运行 goquark login")
                payload = resp.json()
                if not isinstance(payload, dict):
                    raise QuarkError(f"非预期响应：{str(payload)[:200]}")
                if is_auth_payload(payload):
                    raise AuthExpired(f"{payload.get('code')}: {payload.get('message')}")
                return payload
            except (AuthExpired, FatalShareError):
                raise
            except Exception as exc:  # 网络抖动重试
                last_error = exc
                LOG.warning("请求失败（%d/%d）%s %s: %s", attempt + 1, self.retries, method, url, exc)
                if attempt + 1 < self.retries:
                    time.sleep(1.5 * (attempt + 1))
        raise QuarkError(f"请求失败（已重试 {self.retries} 次）：{last_error}")

    def _check(self, payload: Dict[str, Any], what: str) -> Dict[str, Any]:
        code = payload.get("code")
        try:
            c = int(code)
        except (TypeError, ValueError):
            c = -1
        fatal = fatal_message(payload)
        if fatal:
            raise FatalShareError(f"{what} 失败：{fatal}")
        if c not in (0, 200):
            raise QuarkError(f"{what} 失败：code={code} message={payload.get('message')}")
        return payload

    # ---- 分享 ----
    def share_token(self, pwd_id: str, passcode: str) -> str:
        payload = self._request(
            "POST", f"{DRIVE_BASE}/share/sharepage/token",
            params={"__dt": 405, "__t": int(time.time() * 1000)},
            body={"pwd_id": pwd_id, "passcode": passcode, "support_visit_limit_private_share": True},
        )
        fatal = fatal_message(payload)
        if fatal:
            raise FatalShareError(f"获取 stoken 失败：{fatal}")
        stoken = str(as_dict(payload.get("data")).get("stoken") or "")
        if not stoken:
            raise FatalShareError(f"获取 stoken 失败：{payload.get('message')}（链接失效或提取码错误？）")
        return stoken

    def share_detail(self, pwd_id: str, stoken: str, pdir_fid: str,
                     page: int = 1, size: int = 100) -> Dict[str, Any]:
        payload = self._request(
            "GET", f"{DRIVE_BASE}/share/sharepage/detail",
            params={
                "pwd_id": pwd_id, "stoken": stoken, "pdir_fid": pdir_fid or "0",
                "force": 0, "_page": page, "_size": size, "_fetch_total": 1,
                "_sort": "file_type:asc,file_name:asc", "ver": 2, "fetch_share_full_path": 0,
                "app": "clouddrive",
            },
        )
        self._check(payload, "读取分享详情")
        return payload

    def share_entries(self, pwd_id: str, stoken: str, pdir_fid: str) -> List[Dict[str, Any]]:
        """读取分享某目录的全部条目（自动翻页）。目录项含 dir/share_fid_token。"""
        out: List[Dict[str, Any]] = []
        page = 1
        while True:
            payload = self.share_detail(pwd_id, stoken, pdir_fid, page=page, size=100)
            data = as_dict(payload.get("data"))
            batch = as_list(data.get("list"))
            out.extend(x for x in batch if isinstance(x, dict))
            total = 0
            meta = as_dict(data.get("metadata"))
            for key in ("_total", "total"):
                try:
                    total = int(meta.get(key) or 0)
                    break
                except (TypeError, ValueError):
                    continue
            if len(batch) < 100 or (total and len(out) >= total) or not batch:
                break
            page += 1
        return out

    def save_share(self, pwd_id: str, stoken: str, fids: Sequence[str], tokens: Sequence[str],
                   to_pdir_fid: str = "0") -> str:
        """转存一批分享条目到自己网盘的 to_pdir_fid，返回 task_id。"""
        if not fids:
            raise QuarkError("转存列表为空")
        payload = self._request(
            "POST", f"{DRIVE_BASE}/share/sharepage/save",
            params={
                "app": "clouddrive",
                "__dt": int(time.time() * 1000) % 300000,
                "__t": time.time(),
            },
            body={
                "fid_list": list(fids),
                "fid_token_list": list(tokens),
                "to_pdir_fid": to_pdir_fid,
                "pwd_id": pwd_id,
                "stoken": stoken,
                "pdir_fid": "0",
                "pdir_save_all": False,
                "exclude_fids": [],
                "scene": "link",
            },
        )
        self._check(payload, "转存")
        task_id = str(as_dict(payload.get("data")).get("task_id") or "")
        if not task_id:
            raise QuarkError("转存响应没有 task_id")
        return task_id

    def capacity(self) -> Tuple[int, int]:
        """返回 (已用容量, 总容量) 字节数，数据来自 goquark whoami（可靠）。"""
        proc = subprocess.run(
            [self.cfg.goquark_bin, "whoami", "--json"],
            capture_output=True, text=True, timeout=30, check=False,
            env={**os.environ, "GOQUARK_OUTPUT": "json"},
        )
        if proc.returncode != 0:
            return 0, 0
        try:
            payload = json.loads(proc.stdout)
            data = as_dict(payload.get("data"))
            return int(data.get("use_capacity") or 0), int(data.get("total_capacity") or 0)
        except (ValueError, TypeError):
            return 0, 0

    def task(self, task_id: str, timeout: float = 300.0) -> Dict[str, Any]:
        """轮询异步任务直到 status=2（完成）或 3（失败）。"""
        deadline = time.time() + timeout
        retry = 0
        while time.time() < deadline:
            payload = self._request(
                "GET", f"{DRIVE_BASE}/task",
                params={
                    "task_id": task_id, "retry_index": retry,
                    "__dt": 1000, "__t": time.time(),
                },
            )
            if fatal_message(payload):
                raise FatalShareError(f"任务失败：{payload.get('message')}")
            data = as_dict(payload.get("data"))
            status = data.get("status")
            try:
                status = int(status)
            except (TypeError, ValueError):
                status = -1
            if status == 2:
                return payload
            if status == 3:
                msg = str(payload.get("message") or "")
                if "capacity" in msg.lower() or "容量" in msg:
                    meta = as_dict(payload.get("metadata"))
                    missing = meta.get("missing_capacity")
                    extra = f"（还差 {int(missing) / 1024**3:.1f} GB 空间）" if missing else ""
                    raise QuarkError(
                        f"网盘容量不足，转存失败{extra}：{msg}。"
                        "请先清理网盘/回收站，或用 --only/--max-files 缩小范围。"
                    )
                raise QuarkError(f"任务 {task_id} 失败：{msg}")
            retry += 1
            time.sleep(0.5)
        raise QuarkError(f"任务 {task_id} 超时（{timeout:.0f}s）")

    def saved_top_fids(self, task_id: str) -> List[str]:
        data = as_dict(self.task(task_id).get("data"))
        save_as = as_dict(data.get("save_as"))
        return [str(x) for x in as_list(save_as.get("save_as_top_fids"))]

    # ---- 自己的网盘 ----
    def list_my_dir(self, pdir_fid: str = "0") -> List[Dict[str, Any]]:
        out: List[Dict[str, Any]] = []
        page = 1
        while True:
            payload = self._request(
                "GET", f"{DRIVE_BASE}/file/sort",
                params={
                    "pdir_fid": pdir_fid or "0", "_page": page, "_size": 100,
                    "_fetch_total": 1, "_fetch_sub_dirs": 0,
                    "_sort": "file_type:asc,updated_at:desc",
                    "_fetch_full_path": 0, "fetch_all_file": 1, "fetch_risk_file_name": 1,
                },
            )
            self._check(payload, "列目录")
            data = as_dict(payload.get("data"))
            batch = [x for x in as_list(data.get("list")) if isinstance(x, dict)]
            out.extend(batch)
            if len(batch) < 100 or not batch:
                break
            page += 1
        return out

    def delete_files(self, fids: Sequence[str]) -> None:
        """把 fid 移入回收站（异步任务）。"""
        if not fids:
            return
        payload = self._request(
            "POST", f"{DRIVE_BASE}/file/delete",
            body={"action_type": 2, "filelist": list(fids), "exclude_fids": []},
        )
        self._check(payload, "删除")
        task_id = str(as_dict(payload.get("data")).get("task_id") or "")
        if task_id:
            self.task(task_id)

    def purge_recycle(self, fids: Sequence[str]) -> None:
        """可选：从回收站彻底删除（默认不启用，见 --purge-recycle）。"""
        if not fids:
            return
        records: List[str] = []
        page = 1
        while True:
            payload = self._request(
                "GET", f"{DRIVE_BASE}/file/recycle/list",
                params={"_page": page, "_size": 100},
            )
            batch = [x for x in as_list(as_dict(payload.get("data")).get("list")) if isinstance(x, dict)]
            for item in batch:
                if str(item.get("fid")) in set(fids):
                    rid = item.get("record_id")
                    if rid is not None:
                        records.append(str(rid))
            if len(batch) < 100 or not batch:
                break
            page += 1
        if records:
            payload = self._request(
                "POST", f"{DRIVE_BASE}/file/recycle/remove",
                body={"select_mode": 2, "record_list": records},
            )
            self._check(payload, "清空回收站")


# ---------------------------------------------------------------------------
# goquark 下载封装
# ---------------------------------------------------------------------------
@dataclass
class DownloadResult:
    ok: bool
    fid: str
    local_path: str = ""
    error: str = ""


@dataclass
class GoQuarkDownloader:
    cfg: GoQuarkConfig
    out_dir: Path
    dry_run: bool = False
    wait_timeout: float = 1800.0

    def _run(self, args: Sequence[str], timeout: Optional[float] = None) -> subprocess.CompletedProcess:
        return subprocess.run(
            list(args), capture_output=True, text=True, timeout=timeout, check=False
        )

    def ensure_goquark(self) -> None:
        if not (shutil.which(self.cfg.goquark_bin) or Path(self.cfg.goquark_bin).is_file()):
            raise QuarkError(f"找不到 goquark：{self.cfg.goquark_bin}")

    def direct_probe(self, share_url: str) -> DownloadResult:
        """验证 goquark 是否能直接下载分享链接（预期失败）。"""
        self.ensure_goquark()
        proc = self._run([self.cfg.goquark_bin, "download", share_url, str(self.out_dir / "_probe")],
                         timeout=60)
        text = (proc.stdout + proc.stderr).strip()
        LOG.info("goquark 直下探测输出：%s", text[:500] or "(空)")
        return DownloadResult(ok=proc.returncode == 0, fid="", local_path="",
                              error="" if proc.returncode == 0 else text)

    def download_fid(self, fid: str, local_name: str) -> DownloadResult:
        """下载自己网盘里的文件 fid 到 out_dir/local_name。"""
        if self.dry_run:
            LOG.info("[dry-run] goquark download %s -> %s", fid, local_name)
            return DownloadResult(ok=True, fid=fid, local_path=str(self.out_dir / local_name))
        self.ensure_goquark()
        target_dir = self.out_dir
        target_dir.mkdir(parents=True, exist_ok=True)
        try:
            proc = self._run([self.cfg.goquark_bin, "download", fid, str(target_dir / local_name)],
                             timeout=120)
            if proc.returncode != 0:
                text = (proc.stdout + proc.stderr).strip()
                # "已存在" 之类的入队失败信息可能其实任务已在队列，交给 wait_download 判断
                if "already" not in text.lower() and "exist" not in text.lower():
                    return DownloadResult(ok=False, fid=fid, error=text)
        except subprocess.TimeoutExpired:
            # goquark download 只是异步入队；CLI 卡住不代表任务失败，继续轮询队列即可
            LOG.warning("goquark download 入队调用超时（任务可能仍在下载）：fid=%s", fid)
        # goquark download 是异步入队；等待队列里该任务完成
        if not self.wait_download(fid):
            return DownloadResult(ok=False, fid=fid, error="下载队列超时或未完成")
        candidate = target_dir / local_name
        actual = candidate if candidate.exists() else self.find_recent_file(target_dir, local_name)
        return DownloadResult(ok=True, fid=fid, local_path=str(actual or candidate))

    def wait_download(self, fid: str) -> bool:
        """轮询 goquark downloads --json，直到目标 fid 完成/失败。"""
        deadline = time.time() + self.wait_timeout
        saw_task = False
        while time.time() < deadline:
            proc = self._run([self.cfg.goquark_bin, "downloads", "--json"], timeout=30)
            if proc.returncode == 0:
                tasks, _ = parse_downloads_json(proc.stdout)
                found = None
                for task in tasks:
                    if str(task.get("fid")) == str(fid):
                        found = task
                        break
                if found is None:
                    if saw_task:
                        # 该 fid 的任务曾出现、现已从队列消失：视为完成
                        return True
                    # 任务尚未出现在队列（goquark 下载服务启动有延迟），继续等
                else:
                    saw_task = True
                    state = str(found.get("status") or found.get("state") or "").lower()
                    if state in {"done", "completed", "finished", "success", "已完成", "完成"}:
                        return True
                    if state in {"failed", "error", "canceled", "cancelled", "失败"}:
                        LOG.error("下载任务失败：%s", found)
                        return False
            time.sleep(2)
        LOG.warning("等待下载任务 %s 超时（%.0fs）", fid, self.wait_timeout)
        return False

    @staticmethod
    def find_recent_file(root: Path, wanted_name: str) -> Optional[Path]:
        """goquark 可能把文件放到 download_dir；按名字/时间找最近产物。"""
        candidates = list(root.glob("*" + Path(wanted_name).suffix)) if Path(wanted_name).suffix else []
        stem = Path(wanted_name).stem
        candidates += [p for p in root.glob(f"*{stem}*") if p.is_file()]
        files = [p for p in candidates if p.is_file()]
        return max(files, key=lambda p: p.stat().st_mtime) if files else None


def parse_downloads_json(text: str) -> Tuple[List[Dict[str, Any]], List[str]]:
    """解析 goquark downloads --json 的多种可能结构，返回 (任务列表, 完成标识列表)。"""
    try:
        data = json.loads(text)
    except (json.JSONDecodeError, TypeError):
        return [], []
    tasks: List[Any] = []
    if isinstance(data, list):
        tasks = data
    elif isinstance(data, dict):
        for key in ("tasks", "list", "data", "downloads", "items"):
            v = data.get(key)
            if isinstance(v, list):
                tasks = v
                break
            if isinstance(v, dict):
                for k2 in ("tasks", "list", "items"):
                    if isinstance(v.get(k2), list):
                        tasks = v[k2]
                        break
                if tasks:
                    break
    out = [t for t in tasks if isinstance(t, dict)]
    done_keys = [str(t.get("fid") or t.get("task_id") or "") for t in out]
    return out, done_keys


# ---------------------------------------------------------------------------
# 核心流程
# ---------------------------------------------------------------------------
@dataclass
class Stats:
    folders_seen: int = 0
    folders_done: int = 0
    files_seen: int = 0
    files_ok: int = 0
    files_failed: int = 0
    errors: List[str] = field(default_factory=list)


@dataclass
class SyncState:
    """断点续跑状态：记录已完成处理的 (pwd_id, 分享路径) 键。"""
    path: Path
    done: Dict[str, Any] = field(default_factory=dict)

    @classmethod
    def load(cls, path: str) -> "SyncState":
        p = Path(os.path.expanduser(path))
        data: Dict[str, Any] = {}
        if p.is_file():
            try:
                data = json.loads(p.read_text(encoding="utf-8"))
            except (json.JSONDecodeError, OSError):
                data = {}
        return cls(path=p, done=as_dict(data.get("done")))

    def save(self) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.path.write_text(
            json.dumps({"version": 1, "done": self.done}, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )

    def key(self, pwd_id: str, share_path: str) -> str:
        return f"{pwd_id}::{share_path}"

    def is_done(self, pwd_id: str, share_path: str) -> bool:
        return self.key(pwd_id, share_path) in self.done

    def mark(self, pwd_id: str, share_path: str, info: Dict[str, Any]) -> None:
        self.done[self.key(pwd_id, share_path)] = {"ts": time.time(), **info}
        self.save()


@dataclass
class ShareHarvester:
    client: QuarkClient
    downloader: GoQuarkDownloader
    state: SyncState
    out_dir: Path
    stats: Stats = field(default_factory=Stats)
    passcode: str = ""
    save_batch_size: int = 100
    dry_run: bool = False
    keep_cloud_copy: bool = False
    purge_recycle: bool = False
    max_cycles: int = 0
    stop_on_error: bool = False
    only: str = ""
    max_files: int = 0
    _files_done: int = 0

    def _selected(self, share_path: str) -> bool:
        """--only：只处理命中目录；祖先目录放行以便遍历，但不会下载其文件。"""
        if not self.only:
            return True
        # share_path 命中目标、是目标的祖先（路径前缀），或目标在它下面 —— 都放行遍历
        if share_path == "" or share_path.endswith("/" + self.only) or share_path == self.only:
            return True
        # share_path 是 only 的祖先目录：only 以 share_path + "/" 开头
        return self.only.startswith(share_path + "/")

    def _local_dir_for(self, share_path: str) -> Path:
        parts = [safe_component(p) for p in share_path.split("/") if p]
        return self.out_dir.joinpath(*parts)

    def _download_file(self, entry: Dict[str, Any], share_path: str, drive_fid: str = "") -> bool:
        self.stats.files_seen += 1
        # 转存后必须下载“自己网盘里的新 fid”，分享 fid 不在自己网盘里，goquark 无法下载。
        fid = drive_fid or str(entry.get("fid") or "")
        name = safe_component(str(entry.get("file_name") or fid), fallback=fid)
        local_dir = self._local_dir_for(share_path)
        local_rel = str(local_dir / name)
        # 已存在且非空：跳过重复下载（分享 fid 与已转存文件 fid 相同）
        existing = local_dir / name
        if existing.is_file() and existing.stat().st_size > 0:
            LOG.info("  ⏭ 已存在，跳过下载：%s", existing)
            return True
        try:
            local_dir.mkdir(parents=True, exist_ok=True)
        except OSError as exc:
            LOG.error("无法创建本地目录 %s：%s", local_dir, exc)
            self.stats.files_failed += 1
            return False
        result = self.downloader.download_fid(fid, name)
        # goquark 的默认落盘目录可能不是 out_dir；若返回路径不在 out_dir，尝试搬过去
        if result.ok and result.local_path:
            src = Path(result.local_path)
            dst = local_dir / name
            if src.is_file() and src.resolve() != dst.resolve():
                try:
                    dst.parent.mkdir(parents=True, exist_ok=True)
                    shutil.move(str(src), str(dst))
                    result.local_path = str(dst)
                except OSError as exc:
                    LOG.warning("移动下载产物失败（保留原文件）：%s", exc)
        if result.ok:
            self.stats.files_ok += 1
            self._files_done += 1
            LOG.info("  ✅ 已下载：%s", result.local_path or local_rel)
            return True
        self.stats.files_failed += 1
        LOG.error("  ❌ 下载失败 fid=%s：%s", fid, result.error[:300])
        self.stats.errors.append(f"下载失败 {name} (fid={fid}): {result.error[:200]}")
        if self.stop_on_error:
            raise QuarkError("下载失败，按 --stop-on-error 终止")
        return False

    def _save_and_download(self, pwd_id: str, stoken: str, entries: Sequence[Dict[str, Any]],
                           share_path: str) -> Tuple[List[str], bool]:
        """转存一批条目 → 下载其中所有文件 → 返回 (转存得到的顶层 fid, 是否全部成功)。"""
        # --only 模式下，祖先目录只转存“通往目标的子目录”，目标目录只转存文件，
        # 其他无关条目一律跳过，避免测试时转存整棵分享树。
        if self.only:
            filtered = []
            for e in entries:
                name = safe_component(str(e.get("file_name") or ""))
                child = f"{share_path}/{name}".strip("/")
                if e.get("dir") or e.get("file_type") in (0, "0") or not e.get("file"):
                    if self.only.startswith(child + "/") or self.only in child:
                        filtered.append(e)
                elif share_path == self.only or self.only in share_path:
                    filtered.append(e)
            entries = filtered
            if not entries:
                return [], True
        # 只转存文件，不转存目录：转存文件夹会按整棵子树计文件数，
        # 轻易超过用户等级的单次转存上限。目录通过分享 API 递归遍历，单独处理其文件。
        entries = [e for e in entries if e.get("file") and not e.get("dir")]
        if not entries:
            return [], True
        fids = [str(e.get("fid") or "") for e in entries]
        tokens = [str(e.get("share_fid_token") or "") for e in entries]
        saved_top: List[str] = []
        all_ok = True
        # 按“文件数”和“累计体积”双重切批：云盘只有 10GB，转存 oversized 批次会失败。
        # 每批下载完立刻删除其网盘副本，避免多批叠加占满配额。
        max_batch_bytes = 5 * 1024 ** 3
        batches: List[List[int]] = []
        cur: List[int] = []
        cur_bytes = 0
        for idx, e in enumerate(entries):
            sz = int(e.get("size") or 0)
            if cur and (len(cur) >= self.save_batch_size or cur_bytes + sz > max_batch_bytes):
                batches.append(cur)
                cur, cur_bytes = [], 0
            cur.append(idx)
            cur_bytes += sz
        if cur:
            batches.append(cur)
        for idxs in batches:
            batch_fids = [fids[i] for i in idxs]
            batch_tokens = [tokens[i] for i in idxs]
            batch_entries = [entries[i] for i in idxs]
            if self.dry_run:
                LOG.info("[dry-run] 转存 %d 项到网盘根目录：%s", len(batch_fids),
                         [e.get("file_name") for e in batch_entries])
                # 试运行没有真实转存，退化用分享 fid 演示后续步骤（不会真下载）
                batch_saved = batch_fids
            else:
                task_id = self.client.save_share(pwd_id, stoken, batch_fids, batch_tokens, "0")
                batch_saved = self.client.saved_top_fids(task_id)
                LOG.info("  转存任务 %s 完成，新增顶层节点 %d 个", task_id, len(batch_saved))
            if len(batch_saved) != len(batch_entries):
                LOG.warning("转存返回 %d 个 fid，但提交了 %d 项；按最小集合匹配下载",
                            len(batch_saved), len(batch_entries))
            saved_top.extend(batch_saved)
            # 下载：只处理本批里的文件；文件夹递归由主循环逐文件夹转存处理。
            # save_as_top_fids 的顺序与提交的 fid_list 一一对应，因此按索引配对。
            batch_ok = True
            for i, entry in enumerate(batch_entries):
                # API 条目中 file=true 表示普通文件；只有文件才下载，目录由主循环递归处理。
                if entry.get("dir") or not entry.get("file"):
                    continue
                if self.max_files and self._files_done >= self.max_files:
                    LOG.info("达到 --max-files=%d，跳过其余文件", self.max_files)
                    break
                drive_fid = batch_saved[i] if i < len(batch_saved) else ""
                ok = self._download_file(entry, share_path, drive_fid=drive_fid)
                batch_ok = batch_ok and ok
                all_ok = all_ok and ok
            # 本批下载完成，立刻删除本批的网盘副本，释放配额给下一批
            if batch_saved and batch_ok and not self.keep_cloud_copy and not self.dry_run:
                try:
                    self.client.delete_files(batch_saved)
                    LOG.info("  已释放本批 %d 个网盘副本", len(batch_saved))
                except QuarkError as exc:
                    LOG.warning("  释放本批网盘副本失败（不影响已下载文件）：%s", exc)
        return saved_top, all_ok

    def harvest(self, share_url: str) -> Stats:
        pwd_id, code, entry_fid = parse_share_url(share_url, self.passcode)
        # dry-run 也取真实 stoken：这是只读操作，不转存/下载/删除任何东西，
        # 但能让列目录反映分享的真实内容（伪造 stoken 会被服务端拒绝）。
        stoken = self.client.share_token(pwd_id, code)
        LOG.info("分享解析完成：pwd_id=%s 入口 fid=%s", pwd_id, entry_fid or "0")

        # 待处理队列：(分享 pdir_fid, 逻辑路径)。入口可能是某个子文件夹。
        queue: List[Tuple[str, str]] = [(entry_fid, "")]
        cycles = 0
        while queue:
            if self.max_cycles and cycles >= self.max_cycles:
                LOG.warning("达到 --max-cycles=%d，停止（仍有 %d 个待处理目录）", self.max_cycles, len(queue))
                break
            cycles += 1
            pdir_fid, share_path = queue.pop(0)
            if not self._selected(share_path):
                LOG.info("跳过目录（不匹配 --only）：%s", share_path or "/")
                continue
            if self.state.is_done(pwd_id, share_path):
                LOG.info("跳过已完成目录：%s", share_path or "/")
                continue

            label = share_path or "/"
            LOG.info("─── 第 %d 轮：处理分享目录 %s ───", cycles, label)
            entries = (  # dry-run 也需真实列举（只读），保证计划准确
                self.client.share_entries(pwd_id, stoken, pdir_fid)
                if not self.dry_run else self.client.share_entries(pwd_id, stoken, pdir_fid)
            )
            if not entries:
                LOG.info("目录为空，跳过：%s", label)
                self.state.mark(pwd_id, share_path, {"entries": 0})
                continue
            self.stats.folders_seen += 1

            # 把当前目录整体转存 → 下载其中的文件
            saved_top, ok = self._save_and_download(pwd_id, stoken, entries, share_path)

            # 子文件夹压入队列：下一轮单独“转存这个文件夹 → 下载 → 删除”
            for entry in entries:
                if entry.get("dir") or entry.get("file_type") in (0, "0"):
                    child_fid = str(entry.get("fid") or "")
                    child_name = safe_component(str(entry.get("file_name") or child_fid))
                    child_path = f"{share_path}/{child_name}".strip("/")
                    queue.append((child_fid, child_path))

            # 下载完成后删除本轮转存的顶层副本（默认行为）
            if saved_top and ok and not self.keep_cloud_copy:
                if self.dry_run:
                    LOG.info("[dry-run] 删除网盘顶层副本：%s", saved_top)
                else:
                    try:
                        self.client.delete_files(saved_top)
                        if self.purge_recycle:
                            self.client.purge_recycle(saved_top)
                        LOG.info("  已删除本轮转存的 %d 个顶层副本", len(saved_top))
                    except QuarkError as exc:
                        # 清理是非关键步骤：上一轮的同名任务可能仍在处理导致 23004；
                        # 不应因此中止整个下载流程，只记录告警。
                        LOG.warning("  清理网盘副本失败（不影响已下载文件）：%s", exc)
            elif saved_top and not ok:
                LOG.warning("本轮有下载失败，保留 %d 个网盘副本便于排查", len(saved_top))

            if ok:
                self.stats.folders_done += 1
                self.state.mark(pwd_id, share_path, {"entries": len(entries), "saved_top": saved_top})
            else:
                self.stats.errors.append(f"目录处理未全部成功：{label}")

        return self.stats


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------
def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        description="用 goquark 下载夸克分享链接：不能直下时，逐文件夹转存→下载→删除→重复。",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="示例：quark_share_loop.py --dry-run 'https://pan.quark.cn/s/xxxx#/list/share'",
    )
    p.add_argument("share_url", help="夸克分享链接 https://pan.quark.cn/s/xxxx")
    p.add_argument("--passcode", default="", help="提取码（也可放链接 ?pwd= 里）")
    p.add_argument("--out", default=None,
                   help="本地下载根目录（默认读取 goquark 配置里的 download_dir；未配置则用 ~/Downloads/GoQuark）")
    p.add_argument("--config", default=DEFAULT_CONFIG, help="goquark 配置文件路径")
    p.add_argument("--goquark", default=DEFAULT_GOQUARK, help="goquark 可执行文件路径")
    p.add_argument("--state", default="~/.config/goquark/share_loop_state.json", help="断点续跑状态文件")
    p.add_argument("--direct-probe", action="store_true", help="仅验证 goquark 能否直下分享链接（只读）")
    p.add_argument("--dry-run", action="store_true", help="只打印计划，不转存/下载/删除")
    p.add_argument("--max-cycles", type=int, default=0, help="最多执行多少轮转存→下载→删除（0=不限）")
    p.add_argument("--only", default="", help="只处理路径包含该子串的文件夹（用于小范围测试）")
    p.add_argument("--max-files", type=int, default=0, help="最多下载多少个文件（0=不限，用于小范围测试）")
    p.add_argument("--keep-cloud-copy", action="store_true", help="下载后不删除网盘中的转存副本")
    p.add_argument("--keep-cloud-copy-on-error", action="store_true", help="仅当本轮有下载失败时保留副本（默认行为）")
    p.add_argument("--purge-recycle", action="store_true", help="删除后额外从回收站彻底清除（危险）")
    p.add_argument("--stop-on-error", action="store_true", help="任一文件下载失败即终止")
    p.add_argument("--save-batch-size", type=int, default=100, help="单次转存的最大条目数（默认 100）")
    p.add_argument("--timeout", type=float, default=30.0, help="HTTP 超时秒数")
    p.add_argument("--download-timeout", type=float, default=1800.0, help="等待单个 goquark 下载任务的秒数")
    p.add_argument("--yes", action="store_true", help="跳过交互确认（脚本化时使用）")
    p.add_argument("-v", "--verbose", action="count", default=0, help="提高日志级别（-v / -vv）")
    return p


def confirm(prompt: str, yes: bool) -> bool:
    if yes:
        return True
    try:
        return input(prompt + " [y/N]: ").strip().lower() in {"y", "yes"}
    except EOFError:
        return False


def main(argv: Optional[Sequence[str]] = None) -> int:
    args = build_parser().parse_args(argv)
    logging.basicConfig(
        level={0: logging.INFO, 1: logging.DEBUG}.get(min(args.verbose, 1), logging.DEBUG),
        format="%(asctime)s %(levelname)s %(message)s", datefmt="%H:%M:%S",
    )
    try:
        cfg = GoQuarkConfig.load(args.config, args.goquark)
        # 未指定 --out 时，使用 goquark 配置里的 download_dir；
        # goquark 自身在该字段缺失时默认 ~/Downloads/GoQuark，这里保持一致。
        raw_out = args.out or cfg.download_dir or "~/Downloads/GoQuark"
        out_dir = Path(os.path.expanduser(raw_out)).resolve()
        LOG.info("下载目录：%s%s", out_dir, "（来自 goquark 配置）" if not args.out else "（命令行指定）")
        downloader = GoQuarkDownloader(cfg=cfg, out_dir=out_dir, dry_run=args.dry_run,
                                       wait_timeout=args.download_timeout)

        if args.direct_probe:
            LOG.info("验证 goquark 是否能直接下载分享链接……")
            result = downloader.direct_probe(args.share_url)
            if result.ok:
                print("结论：goquark 可以直接下载该分享链接（已是最近路径，无需转存）。")
                return 0
            print("结论：goquark 不能直接下载分享链接。")
            print("事实依据（goquark 输出）：" + (result.error[:800] or "(无输出)"))
            print("可行方案：本脚本的转存→下载→删除循环（去掉 --direct-probe 即可执行）。")
            return 1

        # 真实执行前给出明确风险说明
        if not args.dry_run and not args.yes:
            print("注意：本脚本会向你的夸克网盘转存内容、用 goquark 下载，")
            print("      下载成功后删除刚转存的顶层副本（大量删除操作，请确认理解）。")
            if not confirm("是否继续？", args.yes):
                print("已取消。")
                return 2

        client = QuarkClient(cfg=cfg, timeout=args.timeout)
        # 只读校验登录态（用已知有效的 PC 端 userinfo 路径）
        who = client._request("GET", f"{DRIVE_BASE}/member",
                              params={"fetch_subscribe": "true", "fetch_identity": "true", "_ch": "home", "mi": ""})
        LOG.debug("登录态校验通过：%s", str(who)[:200])

        # 容量预检：转存失败最常见的原因就是空间不足，提前给出明确提示
        try:
            used, total = client.capacity()
            if total and used >= total:
                LOG.warning("网盘已超额：已用 %.1f GB / 总量 %.1f GB，转存会失败；"
                            "请先清理网盘或回收站（--dry-run 不受影响）",
                            used / 1024**3, total / 1024**3)
        except Exception as exc:  # 预检失败不影响主流程
            LOG.debug("容量预检跳过：%s", exc)

        harvester = ShareHarvester(
            client=client, downloader=downloader,
            state=SyncState.load(args.state), out_dir=out_dir,
            passcode=args.passcode, dry_run=args.dry_run,
            keep_cloud_copy=args.keep_cloud_copy, purge_recycle=args.purge_recycle,
            max_cycles=args.max_cycles, stop_on_error=args.stop_on_error,
            only=args.only, max_files=args.max_files,
        )
        stats = harvester.harvest(args.share_url)

        print("\n===== 汇总 =====")
        print(f"处理目录：{stats.folders_done}/{stats.folders_seen}")
        print(f"下载文件：成功 {stats.files_ok} / 失败 {stats.files_failed} / 总计 {stats.files_seen}")
        print(f"本地目录：{out_dir}")
        if stats.errors:
            print("错误明细（前 10 条）：")
            for e in stats.errors[:10]:
                print("  -", e)
        return 0 if stats.files_failed == 0 else 3

    except FatalShareError as exc:
        LOG.error("分享不可恢复：%s", exc)
        return 4
    except AuthExpired as exc:
        LOG.error("登录态失效：%s —— 请先运行 goquark login", exc)
        return 5
    except QuarkError as exc:
        LOG.error("错误：%s", exc)
        return 6
    except KeyboardInterrupt:
        LOG.warning("已中断；已完成的目录记录在状态文件里，重跑可续传。")
        return 130


if __name__ == "__main__":
    sys.exit(main())
