#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
patch_linux_pack.py — 给网易云音乐 Linux 1.2.0.3 主程序里内嵌的 Qt 资源包打补丁

格式见 extract_linux_pack.py（rcc v2：22 字节大端节点，data 段 = [u32 len][data]）。

可补丁性结论（已验证）
----------------------
* rcc 资源**没有校验和**（只有用于排序的 name hash，不参与校验）。
* 绝大多数文本资源（core.js 等）以**未压缩明文**存放，可**原地等长替换**，
  不需要改任何长度字段/偏移，Qt 运行时无感知。
* 长度变化时不能原地改：本资源 data 段末尾只有 6 字节余量（0xc549da → 0xc549e0），
  .rodata 尾部也被其它常量占满。必须**重排 data 段**（本工具实现）：
  保持 data 基址不变（不动 .text 里的 lea），按原顺序重新顺序写入所有条目、
  4 字节对齐，并回写每个文件节点的 dataOffset（u32 BE，节点 +10）。
  前提是新总长 ≤ 原 data 段可用空间；不够时可用 --compress-big 自动把
  最大的未压缩条目改成 zlib 压缩（Qt 运行时解压，功能等价）。

用法
----
    python3 patch_linux_pack.py <in.elf> <out.elf> --rules rules.json [--report rep.txt]

rules.json:
[
  {"path": "/webapp/pub/core.js", "old": "encrypt:!0", "new": "encrypt:!1"},
  {"path": "/webapp/pub/core.js", "old": "APP_CONF.os==\\"linux\\"",
   "new": "APP_CONF.os==\\"linuX\\"", "nth": 3}
]
  path : 资源内路径（以 / 开头，见 MANIFEST.tsv）
  old  : 原始字节串（UTF-8）
  new  : 替换字节串（UTF-8）
  nth  : 只替换第 nth 次出现（从 1 开始）；缺省替换全部
  all  : true 时替换全部（默认）

自检：写完后重新解析 out.elf，逐文件与原文件比较，只有被补丁的文件允许不同。
"""
import argparse
import json
import os
import struct
import sys
import zlib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from extract_linux_pack import (Resource, KNOWN_RESOURCES, be, F_COMPRESSED,  # noqa
                                F_DIRECTORY, NODE_SIZE_V2, detect_resources)

RODATA_END = 0x17B000 + 0xAEE3B7  # .rodata 结束（1.2.0.3；文件偏移 == vaddr）


def align4(x):
    return (x + 3) & ~3


class Packer:
    def __init__(self, blob, tree, name, data, limit):
        self.blob = bytearray(blob)
        self.r = Resource(self.blob, tree, name, data, 2)
        self.tree, self.name, self.data, self.limit = tree, name, data, limit

    def files(self):
        """返回 [(path, node)]，按 dataOffset 排序。"""
        ents = [e for e in self.r.walk() if not e[2]]
        ents.sort(key=lambda e: e[1]["data"])
        return [(p, n) for p, n, _ in ents]

    def read_entry(self, node):
        o = self.data + node["data"]
        (length,) = be("I", self.blob, o)
        body = bytes(self.blob[o + 4:o + 4 + length])
        if node["flags"] & F_COMPRESSED:
            raw_len = be("I", body, 0)[0]
            return zlib.decompress(body[4:]), length, True
        return body, length, False

    def encode_entry(self, payload, compressed):
        if compressed:
            z = zlib.compress(payload, 9)
            body = struct.pack(">I", len(payload)) + z
        else:
            body = payload
        return struct.pack(">I", len(body)) + body

    def patch_node_data_offset(self, idx, new_off):
        o = self.tree + idx * NODE_SIZE_V2
        struct.pack_into(">I", self.blob, o + 10, new_off)

    def patch_node_flags(self, idx, new_flags):
        # rcc v2 node: u32 nameOffset, u16 flags, ...
        o = self.tree + idx * NODE_SIZE_V2 + 4
        struct.pack_into(">H", self.blob, o, new_flags)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("inp")
    ap.add_argument("out")
    ap.add_argument("--rules", required=True)
    ap.add_argument("--report", default=None)
    ap.add_argument("--compress-big", action="store_true",
                    help="空间不足时把最大的未压缩条目改成 zlib 压缩")
    ap.add_argument("--no-selfcheck", action="store_true")
    args = ap.parse_args()

    blob = open(args.inp, "rb").read()
    rules = json.load(open(args.rules))
    res = detect_resources(args.inp, blob)
    rep = []

    # 资源可用空间上界：下一个已知结构（其它资源的 tree/name/data）或 .rodata 末尾
    pts = sorted(set(x for r in res for x in r[:3]))
    by_path = {}
    for tree, name, data, tag in res:
        r = Resource(blob, tree, name, data, 2)
        for path, node, is_dir in r.walk():
            if not is_dir:
                by_path[path] = (tree, name, data, node)

    for path in sorted(set(x["path"] for x in rules)):
        if path not in by_path:
            sys.exit("path not found in resources: %s" % path)
        tree, name, data, node = by_path[path]
        # 该资源的 data 段上界
        r0 = Resource(blob, tree, name, data, 2)
        files = [(p, n) for p, n, d in r0.walk() if not d]
        files.sort(key=lambda e: e[1]["data"])
        last = files[-1][1]
        o = data + last["data"]
        (ln,) = be("I", blob, o)
        data_end = o + 4 + ln
        nxt = [x for x in pts if x > data_end]
        limit = min(nxt) if nxt else RODATA_END
        start = data + files[0][1]["data"]

        pk = Packer(blob, tree, name, data, limit)
        payloads = {}
        for p, n in files:
            payload, stored, comp = pk.read_entry(n)
            payloads[p] = [payload, n, comp, stored]

        # 应用规则
        for rule in [x for x in rules if x["path"] == path]:
            old = rule["old"].encode()
            new = rule["new"].encode()
            payload = payloads[path][0]
            cnt = payload.count(old)
            if cnt == 0:
                sys.exit("pattern not found in %s: %r" % (path, rule["old"]))
            if "nth" in rule:
                i = rule["nth"]
                if i < 1 or i > cnt:
                    sys.exit("nth=%d out of range (found %d) in %s" % (i, cnt, path))
                parts = payload.split(old)
                payload = old.join(parts[:i]) + new + old.join(parts[i:])
                rep.append("PATCH %s nth=%d/%d %r -> %r (len %d->%d)" % (
                    path, i, cnt, rule["old"], rule["new"], len(old), len(new)))
            else:
                payload = payload.replace(old, new)
                rep.append("PATCH %s all(%d) %r -> %r (len %d->%d)" % (
                    path, cnt, rule["old"], rule["new"], len(old), len(new)))
            payloads[path][0] = payload

        # 重排 data 段
        cur = start
        plan = []
        for p, n in files:
            payload, node2, comp, stored = payloads[p]
            entry = pk.encode_entry(payload, comp)
            plan.append((p, node2, entry, comp, payload))
            cur = align4(cur + len(entry))
        if cur > limit:
            if not args.compress_big:
                sys.exit("not enough space: need %x, limit %x (use --compress-big)" % (cur, limit))
            # 把最大的未压缩条目改成压缩
            order = sorted([x for x in plan if not x[3]], key=lambda x: -len(x[4]))
            for p, node2, entry, comp, payload in order:
                newentry = pk.encode_entry(payload, True)
                plan[plan.index((p, node2, entry, comp, payload))] = (p, node2, newentry, True, payload)
                cur = start
                for _p, _n, e2, _c, _pl in plan:
                    cur = align4(cur + len(e2))
                rep.append("RECOMPRESS %s (%d -> %d stored)" % (p, len(entry), len(newentry)))
                if cur <= limit:
                    break
            if cur > limit:
                sys.exit("still not enough space after recompression")

        cur = start
        for p, node2, entry, comp, payload in plan:
            pk.patch_node_data_offset(node2["index"], cur - data)
            # 重新编码后节点 flags 必须与存储形态一致（压缩条目要置 F_COMPRESSED）
            flags = node2["flags"]
            flags = (flags | F_COMPRESSED) if comp else (flags & ~F_COMPRESSED)
            pk.patch_node_flags(node2["index"], flags)
            pk.blob[cur:cur + len(entry)] = entry
            if cur + len(entry) < align4(cur + len(entry)):
                pk.blob[cur + len(entry):align4(cur + len(entry))] = b"\x00" * (
                    align4(cur + len(entry)) - (cur + len(entry)))
            cur = align4(cur + len(entry))
        rep.append("REPACK %s data section: start=%x end=%x (old end=%x limit=%x)" % (
            path, start, cur, data_end, limit))
        blob = bytes(pk.blob)

    open(args.out, "wb").write(blob)
    os.chmod(args.out, 0o755)

    # 自检
    if not args.no_selfcheck:
        new_blob = open(args.out, "rb").read()
        res2 = detect_resources(args.out, new_blob)
        diffs = 0
        total = 0
        for tree, name, data, tag in res2:
            r = Resource(new_blob, tree, name, data, 2)
            for path, node, is_dir in r.walk():
                if is_dir:
                    continue
                total += 1
                payload, _, _ = r.payload(node["data"], node["flags"])
                if path in by_path:
                    t2, n2, d2, node2 = by_path[path]
                    orig, _, _ = Resource(blob if False else open(args.inp, "rb").read(),
                                          t2, n2, d2, 2).payload(node2["data"], node2["flags"])
                    if orig != payload:
                        diffs += 1
                        if diffs <= 5:
                            rep.append("DIFF %s (%d -> %d bytes)" % (path, len(orig), len(payload)))
        rep.append("SELFCHECK files=%d changed=%d (expect %d)" % (
            total, diffs, len(set(x["path"] for x in rules))))

    txt = "\n".join(rep)
    if args.report:
        open(args.report, "w").write(txt + "\n")
    print(txt)


if __name__ == "__main__":
    main()
