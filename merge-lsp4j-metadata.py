#!/usr/bin/env python3
"""Merge classgraph-style LSP4J DTO reflection metadata into agent output.

Mirrors upstream apple/pkl-lsp's reflectionMetadataGenerator
(src/reflectionMetadataGenerator): the native-image tracing agent does not
exercise every LSP endpoint, so classes it never loads are absent from its
reflection metadata. Scanning the fat JAR for all org.eclipse.lsp4j classes and
registering them for reflection closes that gap, as does registering every
org.pkl.lsp method annotated with @JsonRequest/@JsonNotification (the LSP
endpoints lsp4j dispatches reflectively).

Usage: merge-lsp4j-metadata.py <agent-json> <fat-jar> <output-json>
"""

import json
import struct
import sys
import zipfile

LSP4J_PACKAGE = "org.eclipse.lsp4j"
LSP4J_PATH = LSP4J_PACKAGE.replace(".", "/") + "/"
PKL_LSP_PACKAGE = "org.pkl.lsp"
PKL_LSP_PATH = PKL_LSP_PACKAGE.replace(".", "/") + "/"
JSONRPC_SERVICE_ANNOTATIONS = {
    "Lorg/eclipse/lsp4j/jsonrpc/services/JsonRequest;",
    "Lorg/eclipse/lsp4j/jsonrpc/services/JsonNotification;",
}


def lsp4j_class_names(jar_path):
    with zipfile.ZipFile(jar_path) as zf:
        entries = zf.namelist()
    names = set()
    for entry in entries:
        if not entry.startswith(LSP4J_PATH) or not entry.endswith(".class"):
            continue
        if entry.endswith("module-info.class") or entry.endswith("package-info.class"):
            continue
        names.add(entry[: -len(".class")].replace("/", "."))
    return sorted(names)


class _Reader:
    def __init__(self, data):
        self.data = data
        self.pos = 0

    def u1(self):
        v = self.data[self.pos]
        self.pos += 1
        return v

    def u2(self):
        v = struct.unpack_from(">H", self.data, self.pos)[0]
        self.pos += 2
        return v

    def u4(self):
        v = struct.unpack_from(">I", self.data, self.pos)[0]
        self.pos += 4
        return v

    def skip(self, n):
        self.pos += n


def _descriptor_to_class_name(descriptor):
    """Map a JVM method descriptor type to the reflection metadata name form.

    Returns None for primitive types, which carry no class name.
    """
    if descriptor.startswith("["):
        return None
    if descriptor == "V" or descriptor in "BCDFIJSZ":
        return None
    return descriptor[1:-1].replace("/", ".")


def _parameter_types(descriptor):
    """Extract parameter descriptors from a method descriptor."""
    inner = descriptor[1 : descriptor.index(")")]
    types = []
    i = 0
    while i < len(inner):
        start = i
        while inner[i] == "[":
            i += 1
        if inner[i] == "L":
            end = inner.index(";", i)
            i = end + 1
        else:
            i += 1
        types.append(inner[start:i])
    return types


def jsonrpc_methods(class_bytes):
    """Return [(method_name, [parameter_type, ...])] for annotated methods.

    Parses the class file's constant pool to resolve method names, descriptors
    and RuntimeVisibleAnnotations, matching what upstream's ClassGraph scan
    finds for @JsonRequest/@JsonNotification.
    """
    r = _Reader(class_bytes)
    if r.u4() != 0xCAFEBABE:
        return []
    r.u2()
    r.u2()
    cp_count = r.u2()
    cp = [None] * cp_count
    i = 1
    while i < cp_count:
        tag = r.u1()
        if tag == 1:
            length = r.u2()
            raw = r.data[r.pos : r.pos + length]
            r.pos += length
            try:
                cp[i] = ("utf8", raw.decode("utf-8"))
            except UnicodeDecodeError:
                cp[i] = ("utf8", raw.decode("utf-8", errors="replace"))
        elif tag in (3, 4):
            r.skip(4)
        elif tag in (5, 6):
            r.skip(8)
            i += 1
        elif tag in (7, 8, 16, 19, 20):
            cp[i] = (tag, r.u2())
        elif tag in (9, 10, 11, 12, 17, 18):
            a = r.u2()
            b = r.u2()
            cp[i] = (tag, a, b)
        elif tag == 15:
            r.skip(3)
        else:
            raise ValueError(f"unknown constant pool tag {tag}")
        i += 1

    def utf8(idx):
        return cp[idx][1]

    r.skip(2)  # access flags
    r.skip(2)  # this_class
    r.skip(2)  # super_class
    interfaces = r.u2()
    for _ in range(interfaces):
        r.skip(2)

    def skip_attributes():
        count = r.u2()
        for _ in range(count):
            r.skip(2)
            r.skip(r.u4())

    def skip_members():
        count = r.u2()
        for _ in range(count):
            r.skip(2)
            r.skip(2)
            r.skip(2)
            skip_attributes()

    skip_members()  # fields

    result = []
    method_count = r.u2()
    for _ in range(method_count):
        r.skip(2)  # access flags
        name_idx = r.u2()
        desc_idx = r.u2()
        attr_count = r.u2()
        annotated = False
        for _ in range(attr_count):
            attr_name = utf8(r.u2())
            attr_len = r.u4()
            end = r.pos + attr_len
            if attr_name in ("RuntimeVisibleAnnotations", "RuntimeVisibleTypeAnnotations"):
                num_annotations = r.u2()
                for _ in range(num_annotations):
                    type_idx = r.u2()
                    if utf8(type_idx) in JSONRPC_SERVICE_ANNOTATIONS:
                        annotated = True
                    # Skip element-value pairs.
                    num_pairs = r.u2()
                    for _ in range(num_pairs):
                        r.u2()  # element_name_index
                        _skip_element_value(r)
            r.pos = end
        if annotated:
            descriptor = utf8(desc_idx)
            params = [
                _descriptor_to_class_name(p) for p in _parameter_types(descriptor)
            ]
            result.append(
                {
                    "name": utf8(name_idx),
                    "parameterTypes": [
                        p for p in params if p is not None
                    ],
                }
            )
    return result


def _skip_element_value(r):
    tag = chr(r.u1())
    if tag in "BCDFIJSZs":
        r.u2()
    elif tag == "e":
        r.u2()
        r.u2()
    elif tag == "c":
        r.u2()
    elif tag == "@":
        r.u2()
        num_pairs = r.u2()
        for _ in range(num_pairs):
            r.u2()
            _skip_element_value(r)
    elif tag == "[":
        num_values = r.u2()
        for _ in range(num_values):
            _skip_element_value(r)
    else:
        raise ValueError(f"unknown element value tag {tag}")


def pkl_lsp_jsonrpc_classes(jar_path):
    """Return reflection entries for org.pkl.lsp classes with jsonrpc methods."""
    entries = []
    with zipfile.ZipFile(jar_path) as zf:
        for entry in zf.namelist():
            if not entry.startswith(PKL_LSP_PATH) or not entry.endswith(".class"):
                continue
            if entry.endswith("module-info.class") or entry.endswith("package-info.class"):
                continue
            class_name = entry[: -len(".class")].replace("/", ".")
            try:
                methods = jsonrpc_methods(zf.read(entry))
            except Exception:
                continue
            if not methods:
                continue
            entries.append(
                {
                    "type": class_name,
                    "allPublicConstructors": True,
                    "allPublicFields": True,
                    "allDeclaredFields": True,
                    "allDeclaredConstructors": True,
                    "methods": methods,
                }
            )
    return entries


def main():
    if len(sys.argv) != 4:
        print(f"Usage: {sys.argv[0]} <agent-json> <fat-jar> <output-json>", file=sys.stderr)
        return 1

    agent_json, jar_path, output_json = sys.argv[1:4]

    with open(agent_json) as f:
        metadata = json.load(f)

    reflection = [
        elem
        for elem in metadata.get("reflection", [])
        if not (
            isinstance(elem, dict)
            and isinstance(elem.get("type"), str)
            and elem["type"].startswith(LSP4J_PACKAGE)
        )
    ]

    for name in lsp4j_class_names(jar_path):
        reflection.append(
            {
                "type": name,
                "allPublicConstructors": True,
                "allPublicFields": True,
                "allDeclaredFields": True,
                "allDeclaredConstructors": True,
            }
        )

    for elem in pkl_lsp_jsonrpc_classes(jar_path):
        reflection.append(elem)

    # URL protocol handlers: pkl-lsp fetches external-reader modules with
    # java.net.URL; the tracing agent never exercises that path. The
    # --enable-url-protocols option is deprecated in GraalVM 25.6; this is
    # its replacement.
    for handler in (
        "sun.net.www.protocol.http.Handler",
        "sun.net.www.protocol.https.Handler",
    ):
        reflection.append(
            {
                "type": handler,
                "methods": [{"name": "<init>", "parameterTypes": []}],
            }
        )

    metadata["reflection"] = reflection

    with open(output_json, "w") as f:
        json.dump(metadata, f, indent=2)
        f.write("\n")

    return 0


if __name__ == "__main__":
    sys.exit(main())
