#!/usr/bin/env python3
"""下载并安装微信输入法的引擎库与词库到系统引擎目录。

引擎本体（libwxhld*.so 等）与词库归腾讯所有，不能随包分发；脚本从官方服务器
下载固定版本 APK、校验 SHA-256，再在本机打补丁。重复执行是安全的：已安装的
词库不会被覆盖，个人学习数据在用户目录，与本脚本无关。

用法：sudo vtype-setup [--apk /path/to/wxkb_1308_32.apk]
"""

import argparse
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

ENGINE = Path("/usr/lib/wetype-ime/arm64")
# 系统级路径：脚本以 root 运行，不能用 ~（会落到 /root）
APK_CACHE = Path("/var/cache/wetype-ime")
STAGE_ROOT = Path("/var/lib/wetype-ime/apk")

ENGINE_LIBS = (
    "libandromeda.so", "libcryptopp.so", "libc++_shared.so", "libime_net.so",
    "libowl.so", "libprotobuf-lite.so", "libtensorflowlite_c.so", "libwcwss.so",
    "libwxhld.so", "libwxhld_jni.so", "libwechatxlog.so",
)
# 上游补丁脚本的站点是固定地址，只对这一个引擎版本成立；换版本需先改脚本
SUPPORTED_VERSION = "3.5.4"


def log(message: str) -> None:
    print(f"[vtype-setup] {message}", flush=True)


def run_script(name: str, *args: str, env: dict[str, str]) -> None:
    script = ENGINE / "scripts" / name
    if not script.is_file():
        sys.exit(f"安装已损坏，缺少 {script}；请重装 vtype-linux-git")
    subprocess.run(["/usr/bin/bash", str(script), *args], env=env, check=True)


def install_libs(apk_root: Path, env: dict[str, str]) -> None:
    """拷入引擎库闭包并打两个二进制补丁；每次都从 APK 重新拷贝，保证幂等。"""
    source = apk_root / "lib/arm64-v8a"
    lib = ENGINE / "lib"
    lib.mkdir(parents=True, exist_ok=True)
    for name in ENGINE_LIBS:
        shutil.copy2(source / name, lib / name)
    for name in ("17_disable_scan_sig.py", "21_fake_appender.py"):
        subprocess.run([sys.executable, str(ENGINE / "scripts" / name), str(lib / "libwxhld.so")],
                       env=env, check=True)


def install_dicts(apk_root: Path) -> None:
    """只补缺失的词库，不覆盖已存在的；手动更新过的预置词库会被保留。"""
    dicts = ENGINE / "dicts"
    dicts.mkdir(parents=True, exist_ok=True)
    for entry in sorted((apk_root / "assets/config/beta").iterdir()):
        target = dicts / entry.name
        if target.exists() or target.is_symlink():
            continue
        log(f"安装词库 {entry.name}")
        if entry.is_dir():
            shutil.copytree(entry, target)
        else:
            shutil.copy2(entry, target)
    # root 建的文件默认 644；引擎以用户身份读取词库，目录需可遍历
    dicts.chmod(0o755)


def patch_cloud_protocol_dir() -> None:
    """修正 cloud.json 里 protocol_dir 指向包内 cloud/。

    上游 enable 写入的是"脚本所在目录"。通过源码树或 npm 运行时该目录恰好就是
    cloud/，但本包的 vtype-cloud 在 /usr/lib/wetype-ime/arm64/，cloud/ 是它的
    子目录；不修正时 cloud_proxy 按错误路径 import，云功能会静默不生效。
    """
    config = Path("/etc/xdg/wetype-ime/cloud.json")
    if not config.is_file():
        return
    data = json.loads(config.read_text())
    expected = str(ENGINE / "cloud")
    if data.get("protocol_dir") == expected:
        return
    data["protocol_dir"] = expected
    config.write_text(json.dumps(data, ensure_ascii=False, indent=2))
    log(f"已修正 cloud.json 的 protocol_dir → {expected}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apk", type=Path, help=f"使用本机 APK（仍校验 {SUPPORTED_VERSION} 的固定 SHA-256）")
    args = parser.parse_args()

    if os.geteuid() != 0:
        sys.exit("需要 root 权限：sudo vtype-setup")
    if not ENGINE.is_dir():
        sys.exit(f"引擎目录不存在：{ENGINE}；请重装 vtype-linux-git")

    APK_CACHE.mkdir(parents=True, exist_ok=True)
    STAGE_ROOT.mkdir(parents=True, exist_ok=True)
    env = dict(os.environ, WETYPE_APK_ROOT=str(STAGE_ROOT), WETYPE_APK_CACHE=str(APK_CACHE))

    log("下载并校验官方 APK…")
    run_script("prepare_assets.sh", *( [str(args.apk.resolve())] if args.apk else [] ), env=env)
    log("在本机修补引擎库…")
    install_libs(STAGE_ROOT, env)
    install_dicts(STAGE_ROOT)
    # enable 在 vtype-setup 之前执行时先写入旧路径，这里校正
    patch_cloud_protocol_dir()

    log("完成。重启 Fcitx5 后在输入法配置中添加「微信拼音」。")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except subprocess.CalledProcessError as error:
        sys.exit(f"安装失败：{error}")
