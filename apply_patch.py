#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
apply_patch.py — 给网易云音乐 Linux 1.2.0.3 主程序打"eapi 复活补丁"

做两件事（都幂等，可重复执行）：
  1. 原生层：把可执行文件里 serialData 用的旧 linuxapi 密钥 blob（1.2.0.3 为 0xc5c580）
     等长替换为文件里本来就有的新 eapi 密钥 blob。
  2. JS 层：用 rules.json 修改内嵌 Qt 资源 /webapp/pub/core.js 的请求层：
     - 请求层不再走已死的 /api/linux/forward，改走 eapi 分支
     - JS 侧拼 eapi 明文（含 UTF-8 MD5），再交给原生 serialData 做 AES-ECB
     - 修掉 eapi 分支末尾把 params 覆盖回原始表单的 bug
     - 把上报给服务端的 os cookie 从 linux 改为 osx，避免服务端返回空 banner / 截断歌单

用法：
    python3 apply_patch.py --in <原始主程序> --out <补丁后主程序> [--report rep.txt]
    python3 apply_patch.py --in <原始主程序> --out <原始主程序>        # 原地（自动用临时文件）

输入是 Deepin 1.2.0.3 官方 deb 解包出的 /usr/bin/netease-cloud-music。
对已打过补丁的输入再次执行会原样输出（幂等）。

依赖：python3 标准库；patch_linux_pack.py / extract_linux_pack.py / rules.json 与本脚本同目录。
可选自检：--harness <enigma_harness> 会用 a1 的原生调用 harness 验证 serialData 输出。
"""
import argparse
import json
import os
import pathlib
import shutil
import subprocess
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from extract_linux_pack import detect_resources, Resource  # noqa: E402

# 旧 linuxapi 密钥与新 eapi 密钥的 K1 混淆 blob（UTF-16LE，各 88 字节）
# 别问为什么没给密钥，你想要密钥你自己用AI跑去
OLD_B64 = "gImd9ToVxQDrigdssNr6PvKmXJRQRfkZy9Y7e7fao6g="
NEW_B64 = "y1LN8qzeNzxTWX6dVeyshvKmXJRQRfkZy9Y7e7fao6g="
BLOB_LEN = 88
CORE_PATH = "/webapp/pub/core.js"


def read_core(blob, elf_path):
    for tree, name, data, tag in detect_resources(elf_path, blob):
        r = Resource(blob, tree, name, data, 2)
        for path, node, is_dir in r.walk():
            if not is_dir and path == CORE_PATH:
                payload, _, _ = r.payload(node["data"], node["flags"])
                return payload
    raise SystemExit("core.js resource not found in %s" % elf_path)


def patch_key(data):
    """返回 (patched_bytes, message)。等长替换原生密钥 blob。"""
    old = OLD_B64.encode("utf-16le")
    new = NEW_B64.encode("utf-16le")
    assert len(old) == BLOB_LEN and len(new) == BLOB_LEN
    c_old, c_new = data.count(old), data.count(new)
    if c_old == 1:
        if c_new < 1:
            raise SystemExit("new key blob not found; unexpected binary")
        off = data.find(old)
        out = bytearray(data)
        out[off:off + BLOB_LEN] = new
        return bytes(out), "key: patched old blob at 0x%x -> new eapi key" % off
    if c_old == 0 and c_new >= 2:
        return data, "key: already patched (%d new blobs, 0 old)" % c_new
    raise SystemExit("unexpected key blob count: old=%d new=%d" % (c_old, c_new))


def js_state(core, rules):
    """返回 'patched' / 'original'，并校验。"""
    if b"function eP(p,x){return" in core:
        for r in rules:
            if r["new"].encode() not in core:
                raise SystemExit("binary looks partially patched: missing %r" % r["new"][:60])
            if r["old"].encode() in core:
                raise SystemExit("binary looks partially patched: old still present %r" % r["old"][:60])
        return "patched"
    for r in rules:
        cnt = core.count(r["old"].encode())
        if cnt == 0:
            raise SystemExit("pattern not found in core.js: %r" % r["old"][:80])
        if "nth" in r and cnt < r["nth"]:
            raise SystemExit("nth out of range for %r" % r["old"][:80])
    return "original"


def main():
    ap = argparse.ArgumentParser(description="Apply eapi revival patch to netease-cloud-music 1.2.0.3 ELF")
    ap.add_argument("--in", dest="inp", required=True, help="原始主程序（可已打过补丁）")
    ap.add_argument("--out", required=True, help="输出文件（可与 --in 相同）")
    ap.add_argument("--rules", default=str(HERE / "rules.json"))
    ap.add_argument("--report", default=None)
    ap.add_argument("--harness", default=None, help="可选：enigma_harness 路径，用原生函数验证 serialData")
    args = ap.parse_args()

    rules = json.load(open(args.rules))
    in_path = pathlib.Path(args.inp)
    out_path = pathlib.Path(args.out)
    if not in_path.is_file():
        raise SystemExit("input file not found: %s" % in_path)
    data = in_path.read_bytes()
    rep = []

    # 1) 原生密钥
    data, msg = patch_key(data)
    rep.append(msg)

    # 2) JS 资源
    core = read_core(data, str(in_path))
    state = js_state(core, rules)
    if state == "patched":
        rep.append("js: already patched (%d rules verified)" % len(rules))
    else:
        tmpdir = tempfile.mkdtemp(prefix="ncm-patch-")
        try:
            tmp_in = os.path.join(tmpdir, "in.elf")
            tmp_out = os.path.join(tmpdir, "out.elf")
            pathlib.Path(tmp_in).write_bytes(data)
            cmd = [sys.executable, str(HERE / "patch_linux_pack.py"), tmp_in, tmp_out,
                   "--rules", args.rules, "--compress-big"]
            res = subprocess.run(cmd, capture_output=True, text=True)
            if res.returncode != 0:
                sys.stderr.write(res.stdout + "\n" + res.stderr)
                raise SystemExit("patch_linux_pack.py failed (rc=%d)" % res.returncode)
            for line in res.stdout.splitlines():
                if line.startswith(("PATCH ", "REPACK ", "RECOMPRESS ", "SELFCHECK ")):
                    rep.append("js: " + line)
            data = pathlib.Path(tmp_out).read_bytes()
        finally:
            shutil.rmtree(tmpdir, ignore_errors=True)

    # 写输出（原地安全）
    out_path.parent.mkdir(parents=True, exist_ok=True)
    if out_path.exists() and out_path.resolve() == in_path.resolve():
        tmp = out_path.with_name(out_path.name + ".tmp")
        tmp.write_bytes(data)
        os.chmod(tmp, 0o755)
        os.replace(tmp, out_path)
    else:
        out_path.write_bytes(data)
        os.chmod(out_path, 0o755)

    # 3) 最终自检
    final = out_path.read_bytes()
    old = OLD_B64.encode("utf-16le")
    new = NEW_B64.encode("utf-16le")
    if final.count(old) != 0 or final.count(new) != 2:
        raise SystemExit("key selfcheck failed: old=%d new=%d" % (final.count(old), final.count(new)))
    core2 = read_core(final, str(out_path))
    if js_state(core2, rules) != "patched":
        raise SystemExit("js selfcheck failed")
    rep.append("SELFCHECK key=ok (new blobs=2) js=ok (%d rules)" % len(rules))

    if args.harness:
        res = subprocess.run([args.harness, str(out_path), "hello"], capture_output=True, text=True)
        line = [l for l in res.stdout.splitlines() if l.startswith("serialData") and " out=" in l]
        out = line[0].strip() if line else res.stdout.strip()
        rep.append("HARNESS %s" % out)
        expect = "3329CABA8FB561FF0086A5823D14F529"
        if expect not in out:
            raise SystemExit("harness check failed: %s (expected %s)" % (out, expect))
        rep.append("HARNESS serialData('hello') matches new eapi key (%s)" % expect)

    text = "\n".join(rep)
    if args.report:
        pathlib.Path(args.report).write_text(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
