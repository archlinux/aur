"""A MaxMind DB with one network, 8.8.8.8/32 in the United States, for smrunner's GeoIP test.

The test of SourceMod's GeoIP extension looks up 8.8.8.8 and expects "USA", which upstream's archive
finds in the GeoLite2 database of SourceMod's release package. SourceMod's own package has none, and
geoipupdate's needs an account, so check() writes the one record the test reads (country.iso_code)
in the MaxMind DB format, version 2.0: https://maxmind.github.io/MaxMind-DB/
"""

import argparse
import ipaddress
import os
import struct
from pathlib import Path

# The types of the data section's control byte; those from 8 on are extended types
UTF8_STRING = 2
UINT16 = 5
UINT32 = 6
MAP = 7
UINT64 = 9
ARRAY = 11

RECORD_SIZE = 24
METADATA_MARKER = b"\xab\xcd\xefMaxMind.com"


def control(kind: int, size: int) -> bytes:
    """The control byte of a value, the extended type's byte, and the size's byte from 29 to 284."""
    if size >= 285:
        raise ValueError("no sizes of 285 and more")
    size_field, size_bytes = (size, b"") if size < 29 else (29, bytes([size - 29]))
    if kind < 8:
        return bytes([kind << 5 | size_field]) + size_bytes
    return bytes([size_field, kind - 7]) + size_bytes


def encode(value: object) -> bytes:
    """A value of the data section: strings, maps, lists, and integers with their type."""
    if isinstance(value, str):
        data = value.encode()
        return control(UTF8_STRING, len(data)) + data
    if isinstance(value, dict):
        return control(MAP, len(value)) + b"".join(
            encode(key) + encode(item) for key, item in value.items()
        )
    if isinstance(value, list):
        return control(ARRAY, len(value)) + b"".join(encode(item) for item in value)
    if isinstance(value, tuple):
        kind, number = value
        data = number.to_bytes((number.bit_length() + 7) // 8, "big")
        return control(kind, len(data)) + data
    raise TypeError(f"no encoding for {value!r}")


def database(network: str, record: dict[str, object]) -> bytes:
    """An IPv4 database with the record for every address of the network."""
    address = ipaddress.IPv4Network(network)
    bits = [
        (int(address.network_address) >> (31 - depth)) & 1
        for depth in range(address.prefixlen)
    ]
    # One node for each bit of the prefix: the record of the address's bit leads to the next node,
    # the last one to the data, the other record to nothing (the node count)
    node_count = len(bits)
    data_pointer = node_count + 16
    tree = b""
    for depth, bit in enumerate(bits):
        onward = depth + 1 if depth + 1 < node_count else data_pointer
        left, right = (onward, node_count) if bit == 0 else (node_count, onward)
        tree += struct.pack(">I", left)[1:] + struct.pack(">I", right)[1:]
    metadata = {
        "node_count": (UINT32, node_count),
        "record_size": (UINT16, RECORD_SIZE),
        "ip_version": (UINT16, 4),
        "database_type": "smrunner-GeoIP-Test",
        "languages": ["en"],
        "binary_format_major_version": (UINT16, 2),
        "binary_format_minor_version": (UINT16, 0),
        # libmaxminddb takes 0 for a missing one: makepkg's time of the sources, else the epoch's
        # first second
        "build_epoch": (UINT64, int(os.environ.get("SOURCE_DATE_EPOCH", "1"))),
        "description": {
            "en": "8.8.8.8 in the United States, for smrunner's GeoIP test"
        },
    }
    return tree + bytes(16) + encode(record) + METADATA_MARKER + encode(metadata)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("output", type=Path, help="the database to write (.mmdb)")
    arguments = parser.parse_args()
    arguments.output.write_bytes(
        database("8.8.8.8/32", {"country": {"iso_code": "US"}})
    )


if __name__ == "__main__":
    main()
