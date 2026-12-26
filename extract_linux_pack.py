#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
extract_linux_pack.py — 解出网易云音乐 Linux 1.2.0.3 主程序里内嵌的 Qt 资源包（rcc v2 格式）

背景
----
`netease-cloud-music`（13MB ELF）里没有 ZIP，界面资源是**编译进 .rodata 的 Qt 资源**
（`qRegisterResourceData(version=2, tree, name, data)`，共 5 处注册）。
rcc v2 的节点是 22 字节（大端）：

    u32 nameOffset            # 相对 name 表
    u16 flags                 # 0x01=Compressed(zlib) 0x02=Directory 0x04=CompressedZstd
    dir : u32 childCount, u32 firstChild      # firstChild 是节点下标，节点地址 = tree + idx*22
    file: u16 country, u16 language, u32 dataOffset
    u64 lastModified          # 毫秒时间戳（Qt 5.9 rcc v2 追加）

name 表项：u16 len, u32 hash, len 个 UTF-16BE 字符。
data 段：u32 length, 然后 (压缩时) u32 未压缩长度 + zlib 数据，否则原始数据。

用法
----
    python3 extract_linux_pack.py <elf> <outdir> [--manifest manifest.tsv] [--json manifest.json]

只用标准库。
"""
import argparse
import json
import os
import struct
import subprocess
import sys
import zlib

NODE_SIZE_V2 = 22
NODE_SIZE_V1 = 14
F_COMPRESSED = 0x01
F_DIRECTORY = 0x02
F_ZSTD = 0x04

# 已确认的 5 处 qRegisterResourceData(2, tree, name, data)（vaddr == 文件偏移，.rodata）
KNOWN_RESOURCES = [
    # (tree, name, data, 备注) — 1.2.0.3-1 官方 deb 主程序
    (0x195B20, 0x195B80, 0x195BE0, "channel"),
    (0x196520, 0x196620, 0x196800, "styles"),
    (0x197700, 0x1977E0, 0x197960, "misc"),
    (0x1E4380, 0x1ECF00, 0x1F3C40, "webapp"),
    (0xC4B5E0, 0xC4B640, 0xC4B6A0, "i18n"),
]


def be(fmt, buf, off=0):
    return struct.unpack_from(">" + fmt, buf, off)


class Resource:
    def __init__(self, blob, tree, name, data, version=2):
        self.blob = blob
        self.tree = tree
        self.name = name
        self.data = data
        self.version = version
        self.node_size = NODE_SIZE_V2 if version >= 2 else NODE_SIZE_V1

    def node(self, idx):
        o = self.tree + idx * self.node_size
        if o + self.node_size > len(self.blob):
            raise IndexError("node %d out of range" % idx)
        name_off, flags = be("IH", self.blob, o)
        if flags & F_DIRECTORY:
            cnt, first = be("II", self.blob, o + 6)
            n = dict(name=name_off, flags=flags, count=cnt, first=first, index=idx)
        else:
            country, lang, doff = be("HHI", self.blob, o + 6)
            n = dict(name=name_off, flags=flags, country=country, lang=lang,
                     data=doff, index=idx)
        if self.node_size >= 22:
            n["mtime"] = be("Q", self.blob, o + 14)[0]
        return n

    def name_of(self, name_off):
        o = self.name + name_off
        ln, _hash = be("HI", self.blob, o)
        raw = self.blob[o + 6:o + 6 + ln * 2]
        return raw.decode("utf-16-be")

    def payload(self, data_off, flags):
        o = self.data + data_off
        (length,) = be("I", self.blob, o)
        body = self.blob[o + 4:o + 4 + length]
        if flags & F_ZSTD:
            raise NotImplementedError("zstd entry not supported")
        if flags & F_COMPRESSED:
            raw_len = be("I", body, 0)[0]
            out = zlib.decompress(body[4:])
            if len(out) != raw_len:
                raise ValueError("size mismatch %d != %d" % (len(out), raw_len))
            return out, length, raw_len
        return body, length, length

    def walk(self):
        """深度优先遍历，返回 (path, node) 列表。node0 是虚拟根。"""
        out = []

        def rec(idx, prefix, depth):
            n = self.node(idx)
            if depth == 0:
                # 虚拟根：只有 children，没有自己的名字
                for i in range(n["first"], n["first"] + n["count"]):
                    rec(i, prefix, depth + 1)
                return
            nm = self.name_of(n["name"])
            path = prefix + "/" + nm
            if n["flags"] & F_DIRECTORY:
                out.append((path, n, True))
                for i in range(n["first"], n["first"] + n["count"]):
                    rec(i, path, depth + 1)
            else:
                out.append((path, n, False))

        rec(0, "", 0)
        return out


def detect_resources(elf_path, blob):
    """优先用 objdump 找 qRegisterResourceData 的调用点，失败则用已知偏移表。"""
    found = []
    try:
        out = subprocess.run(
            ["objdump", "-d", "--no-show-raw-insn", elf_path],
            capture_output=True, text=True, timeout=600).stdout
        lines = out.splitlines()
        plt = None
        for i, ln in enumerate(lines):
            if "qRegisterResourceData" in ln and ln.endswith(">:"):
                plt = ln.split()[1]
        if plt:
            for i, ln in enumerate(lines):
                # objdump prints the call target without leading zeroes but
                # the PLT label is zero-padded; match on the symbol name.
                if ("call" in ln) and plt in ln:
                    addrs = []
                    for j in range(i - 1, max(0, i - 8), -1):
                        l = lines[j]
                        if "# " in l and "lea" in l:
                            addrs.append(int(l.split("# ")[1].split()[0], 16))
                        if len(addrs) == 3:
                            break
                    if len(addrs) == 3:
                        data, name, tree = addrs
                        found.append((tree, name, data, "objdump"))
    except Exception as e:  # noqa
        sys.stderr.write("objdump detect failed: %s\n" % e)
    if not found:
        found = list(KNOWN_RESOURCES)
    # 校验：name 表第一项必须是合法 UTF-16BE
    ok = []
    for tree, name, data, tag in found:
        try:
            ln = be("H", blob, name)[0]
            s = blob[name + 6:name + 6 + ln * 2].decode("utf-16-be")
            if ln and all(c.isprintable() for c in s):
                ok.append((tree, name, data, tag))
        except Exception:
            pass
    return ok


def mime_of(path):
    p = path.lower()
    for ext, m in ((".html", "text/html"), (".htm", "text/html"), (".js", "application/javascript"),
                   (".css", "text/css"), (".less", "text/less"), (".json", "application/json"),
                   (".svg", "image/svg+xml"), (".png", "image/png"), (".jpg", "image/jpeg"),
                   (".jpeg", "image/jpeg"), (".gif", "image/gif"), (".ico", "image/x-icon"),
                   (".woff", "font/woff"), (".woff2", "font/woff2"), (".ttf", "font/ttf"),
                   (".qm", "application/octet-stream"), (".dic", "text/plain"),
                   (".txt", "text/plain"), (".xml", "text/xml")):
        if p.endswith(ext):
            return m
    return "application/octet-stream"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("elf")
    ap.add_argument("outdir")
    ap.add_argument("--manifest", default=None)
    ap.add_argument("--json", default=None)
    ap.add_argument("--only", default=None, help="只导出名字包含该子串的路径")
    ap.add_argument("--list", action="store_true", help="只列清单，不落盘")
    args = ap.parse_args()

    blob = open(args.elf, "rb").read()
    res = detect_resources(args.elf, blob)
    rows = []
    total = 0
    for tree, name, data, tag in res:
        r = Resource(blob, tree, name, data, 2)
        try:
            entries = r.walk()
        except Exception as e:  # noqa
            sys.stderr.write("resource %x failed: %s\n" % (tree, e))
            continue
        for path, node, is_dir in entries:
            if is_dir:
                rows.append(dict(path=path + "/", dir=1, tree=hex(tree)))
                continue
            try:
                payload, stored, raw = r.payload(node["data"], node["flags"])
            except Exception as e:  # noqa
                rows.append(dict(path=path, dir=0, tree=hex(tree), error=str(e)))
                continue
            rows.append(dict(path=path, dir=0, tree=hex(tree), node=node["index"],
                             flags=node["flags"],
                             compressed=bool(node["flags"] & F_COMPRESSED),
                             stored=stored, size=len(payload), data_off=hex(r.data + node["data"]),
                             mtime=node.get("mtime", 0), mime=mime_of(path)))
            total += len(payload)
            if args.only and args.only not in path:
                continue
            if not args.list:
                dst = os.path.join(args.outdir, path.lstrip("/"))
                os.makedirs(os.path.dirname(dst), exist_ok=True)
                with open(dst, "wb") as f:
                    f.write(payload)

    files = [r for r in rows if not r.get("dir")]
    if args.manifest:
        with open(args.manifest, "w") as f:
            f.write("path\tsize\tstored\tflags\tcompressed\tmime\tdata_off\tnode\n")
            for r in files:
                f.write("%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n" % (
                    r["path"], r.get("size", ""), r.get("stored", ""), r.get("flags", ""),
                    int(r.get("compressed", 0)), r.get("mime", ""), r.get("data_off", ""),
                    r.get("node", "")))
    if args.json:
        with open(args.json, "w") as f:
            json.dump(rows, f, ensure_ascii=False, indent=1)

    comp = sum(1 for r in files if r.get("compressed"))
    err = [r for r in files if r.get("error")]
    print("resources: %d  entries: %d  files: %d  dirs: %d  compressed: %d  errors: %d" % (
        len(res), len(rows), len(files), len(rows) - len(files), comp, len(err)))
    print("total uncompressed bytes: %d (%.2f MB)" % (total, total / 1048576.0))
    for r in err[:10]:
        print("  ERR", r["path"], r["error"])
    tops = {}
    for r in files:
        k = r["path"].split("/")[1] if r["path"].count("/") > 1 else r["path"]
        tops[k] = tops.get(k, 0) + 1
    print("top-level:", ", ".join("%s=%d" % kv for kv in sorted(tops.items())))


if __name__ == "__main__":
    main()
