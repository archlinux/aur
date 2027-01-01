#!/usr/bin/env python3
"""Create a versioned, resumable Wikimedia Commons MIDI snapshot."""

import argparse
import hashlib
import html
import json
import os
import re
import subprocess
import sys
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from collections import deque
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from pathlib import Path

API_URL = "https://commons.wikimedia.org/w/api.php"
ROOT_CATEGORY = "Category:MIDI files"
USER_AGENT = (
    "wikimedia-midi-files-snapshot/1.0 "
    "(https://github.com/mxmilkiib/pkgs; AUR package maintenance)"
)
BATCH_SIZE = 50
MIDI_EXTENSIONS = {".mid", ".midi", ".kar"}


def api_query(params):
    body = urllib.parse.urlencode({
        "action": "query",
        "format": "json",
        "formatversion": "2",
        "maxlag": "5",
        **params,
    }).encode()

    for attempt in range(8):
        request = urllib.request.Request(
            API_URL,
            data=body,
            headers={"User-Agent": USER_AGENT},
        )
        try:
            with urllib.request.urlopen(request, timeout=60) as response:
                data = json.load(response)
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
            if attempt == 7:
                raise RuntimeError(f"Wikimedia API request failed: {exc}") from exc
            time.sleep(min(2 ** attempt, 30))
            continue

        error = data.get("error")
        if not error:
            return data
        if error.get("code") == "maxlag" and attempt < 7:
            time.sleep(min(5 * (attempt + 1), 30))
            continue
        raise RuntimeError(f"Wikimedia API error: {error}")

    raise RuntimeError("Wikimedia API request failed after retries")


def category_members(category):
    continuation = {}
    while True:
        data = api_query({
            "list": "categorymembers",
            "cmtitle": category,
            "cmtype": "file|subcat",
            "cmlimit": "500",
            **continuation,
        })
        yield from data.get("query", {}).get("categorymembers", [])
        if "continue" not in data:
            break
        continuation = data["continue"]
        time.sleep(0.1)


def crawl_category_tree(root):
    categories = set()
    files = {}
    queue = deque([root])

    while queue:
        category = queue.popleft()
        if category in categories:
            continue
        categories.add(category)
        for member in category_members(category):
            if member.get("ns") == 6 and os.path.splitext(member["title"])[1].lower() in MIDI_EXTENSIONS:
                files[member["title"]] = member.get("pageid")
            elif member.get("ns") == 14 and member["title"] not in categories:
                queue.append(member["title"])
        time.sleep(0.1)

    return sorted(categories), files


def chunks(items, size):
    for index in range(0, len(items), size):
        yield items[index:index + size]


def metadata_text(metadata, key):
    value = metadata.get(key, {}).get("value", "")
    value = re.sub(r"<[^>]+>", "", value)
    return re.sub(r"\s+", " ", html.unescape(value)).strip()


def fetch_metadata(titles):
    records = []
    for batch_number, batch in enumerate(chunks(titles, BATCH_SIZE), 1):
        data = api_query({
            "prop": "imageinfo",
            "titles": "|".join(batch),
            "iiprop": "url|size|mime|sha1|extmetadata",
        })
        pages = data.get("query", {}).get("pages", [])
        for page in pages:
            imageinfo = page.get("imageinfo", [])
            if not imageinfo:
                continue
            info = imageinfo[0]
            metadata = info.get("extmetadata", {})
            url = info.get("url", "")
            if url:
                parsed_url = urllib.parse.urlsplit(url)
                url = urllib.parse.urlunsplit((parsed_url.scheme, parsed_url.netloc, parsed_url.path, "", ""))
            records.append({
                "pageid": page.get("pageid"),
                "title": page.get("title"),
                "url": url,
                "descriptionurl": info.get("descriptionurl"),
                "size": info.get("size"),
                "mime": info.get("mime"),
                "sha1": info.get("sha1"),
                "license": metadata_text(metadata, "LicenseShortName"),
                "license_url": metadata_text(metadata, "LicenseUrl"),
                "usage_terms": metadata_text(metadata, "UsageTerms"),
                "attribution": metadata_text(metadata, "Attribution"),
                "artist": metadata_text(metadata, "Artist"),
                "credit": metadata_text(metadata, "Credit"),
            })
        print(f"metadata: {min(batch_number * BATCH_SIZE, len(titles))}/{len(titles)}", flush=True)
        time.sleep(0.2)
    return records


def safe_filename(title, pageid):
    name = unicodedata.normalize("NFC", title.removeprefix("File:"))
    name = "".join("_" if ord(char) < 32 or char in '/\\' else char for char in name)
    name = name.strip() or f"file-{pageid}"

    encoded_length = len(name.encode())
    if encoded_length > 180:
        stem, suffix = os.path.splitext(name)
        keep = 180 - len(suffix.encode()) - len(str(pageid).encode()) - 2
        while len(stem.encode()) > keep:
            stem = stem[:-1]
        name = f"{stem}-{pageid}{suffix}"
    return name


def assign_filenames(records):
    used = {}
    for record in sorted(records, key=lambda item: item["title"]):
        filename = safe_filename(record["title"], record["pageid"])
        key = filename.casefold()
        if key in used:
            stem, suffix = os.path.splitext(filename)
            filename = f"{stem}__{record['pageid']}{suffix}"
            key = filename.casefold()
        if key in used:
            raise RuntimeError(f"unable to choose a unique filename for {record['title']}")
        used[key] = record["title"]
        record["filename"] = filename
    return sorted(records, key=lambda item: item["filename"].casefold())


def file_hashes(path):
    sha1 = hashlib.sha1()
    sha256 = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            sha1.update(block)
            sha256.update(block)
    return sha1.hexdigest(), sha256.hexdigest()


def download_one(record, destination):
    if destination.exists():
        try:
            sha1, sha256 = file_hashes(destination)
            if sha1 == record["sha1"]:
                record["sha256"] = sha256
                return "cached"
        except OSError:
            pass

    temporary = destination.with_name(destination.name + ".part")
    for attempt in range(6):
        try:
            subprocess.run([
                "curl",
                "--ipv4",
                "--fail",
                "--location",
                "--silent",
                "--show-error",
                "--retry", "3",
                "--connect-timeout", "30",
                "--max-time", "120",
                "--user-agent", USER_AGENT,
                "--output", str(temporary),
                record["url"],
            ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
            sha1, sha256 = file_hashes(temporary)
            if sha1 != record["sha1"]:
                raise RuntimeError(f"SHA-1 mismatch for {record['title']}")
            os.replace(temporary, destination)
            record["sha256"] = sha256
            time.sleep(0.05)
            return "downloaded"
        except (subprocess.CalledProcessError, TimeoutError, OSError, RuntimeError) as exc:
            if attempt == 5:
                raise RuntimeError(f"download failed for {record['title']}: {exc}") from exc
            time.sleep(min(2 ** attempt, 30))

    raise RuntimeError(f"download failed for {record['title']}")


def write_metadata(workdir, root, categories, records, version, generated_at):
    license_counts = {}
    for record in records:
        license_name = record["license"] or "unspecified"
        license_counts[license_name] = license_counts.get(license_name, 0) + 1

    manifest = {
        "snapshot_version": version,
        "generated_at": generated_at,
        "root_category": root,
        "category_count": len(categories),
        "categories": categories,
        "file_count": len(records),
        "license_counts": dict(sorted(license_counts.items())),
        "files": records,
    }
    (workdir / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    with (workdir / "ATTRIBUTION.txt").open("w", encoding="utf-8") as output:
        output.write(f"Wikimedia Commons MIDI snapshot {version}\n")
        output.write(f"Generated: {generated_at}\n")
        output.write(f"Root category: https://commons.wikimedia.org/wiki/{urllib.parse.quote(root.replace(' ', '_'))}\n\n")
        output.write("Each file remains under the license shown on its Wikimedia Commons file page.\n")
        output.write("Machine-readable metadata is in manifest.json.\n\n")
        for record in records:
            artist = record["artist"] or "unknown author"
            attribution = record["attribution"]
            license_name = record["license"] or "unspecified license"
            output.write(f"{record['filename']}\n")
            output.write(f"  Title: {record['title']}\n")
            output.write(f"  Author: {artist}\n")
            if attribution and attribution != artist:
                output.write(f"  Attribution: {attribution}\n")
            output.write(f"  License: {license_name}\n")
            if record["license_url"]:
                output.write(f"  License URL: {record['license_url']}\n")
            output.write(f"  File page: {record['descriptionurl']}\n\n")


def create_archive(workdir, output_dir, version, records):
    archive_basename = f"wikimedia-midi-files-{version}"
    archive_path = output_dir / f"{archive_basename}.tar.zst"
    filelist_path = workdir / "archive-files.txt"

    members = ["manifest.json", "ATTRIBUTION.txt"]
    members.extend(f"files/{record['filename']}" for record in records)
    filelist_path.write_text("\n".join(members) + "\n", encoding="utf-8")

    year, month, day = (int(part) for part in version.split(".")[:3])
    epoch = int(datetime(year, month, day, tzinfo=timezone.utc).timestamp())
    subprocess.run([
        "tar",
        "--sort=name",
        f"--mtime=@{epoch}",
        "--owner=0",
        "--group=0",
        "--numeric-owner",
        "--verbatim-files-from",
        "--zstd",
        "-cf", str(archive_path),
        "-C", str(workdir),
        "--transform", f"s,^,{archive_basename}/,",
        "-T", str(filelist_path),
    ], check=True)

    digest = hashlib.sha256(archive_path.read_bytes()).hexdigest()
    (output_dir / f"{archive_basename}.tar.zst.sha256").write_text(
        f"{digest}  {archive_path.name}\n",
        encoding="utf-8",
    )
    return archive_path, digest


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", default=datetime.now(timezone.utc).strftime("%Y.%m.%d"))
    parser.add_argument("--output", type=Path, default=Path("dist"))
    args = parser.parse_args()

    version = args.version
    output_dir = args.output.resolve()
    workdir = output_dir / f".work-{version}"
    filesdir = workdir / "files"
    filesdir.mkdir(parents=True, exist_ok=True)

    print("enumerating Wikimedia Commons categories", flush=True)
    categories, files = crawl_category_tree(ROOT_CATEGORY)
    titles = sorted(files)
    print(f"found {len(titles)} files in {len(categories)} categories", flush=True)

    metadata_cache = workdir / "metadata-cache.json"
    records = None
    if metadata_cache.exists():
        try:
            cached_metadata = json.loads(metadata_cache.read_text(encoding="utf-8"))
            if cached_metadata.get("titles") == titles:
                cached_records = cached_metadata.get("records")
                if isinstance(cached_records, list):
                    records = cached_records
                    print(f"using cached metadata for {len(records)} files", flush=True)
        except (OSError, TypeError, json.JSONDecodeError):
            records = None

    if records is None:
        records = fetch_metadata(titles)
        if len(records) != len(titles):
            raise RuntimeError(f"metadata count mismatch: {len(records)} records for {len(titles)} files")
        temporary = metadata_cache.with_suffix(".json.part")
        temporary.write_text(
            json.dumps({"titles": titles, "records": records}, ensure_ascii=False) + "\n",
            encoding="utf-8",
        )
        os.replace(temporary, metadata_cache)
    elif len(records) != len(titles):
        raise RuntimeError(f"cached metadata count mismatch: {len(records)} records for {len(titles)} files")
    records = assign_filenames(records)
    invalid = [
        record["title"] for record in records
        if not record.get("url") or not record.get("sha1") or record.get("mime") != "audio/midi"
    ]
    if invalid:
        raise RuntimeError(f"invalid file metadata for {len(invalid)} files: {', '.join(invalid[:5])}")

    downloaded = 0
    cached = 0
    completed = 0
    with ThreadPoolExecutor(max_workers=6) as executor:
        futures = {
            executor.submit(download_one, record, filesdir / record["filename"]): record
            for record in records
        }
        for future in as_completed(futures):
            result = future.result()
            completed += 1
            if result == "downloaded":
                downloaded += 1
            else:
                cached += 1
            if completed % 500 == 0 or completed == len(records):
                print(f"files: {completed}/{len(records)} ({downloaded} downloaded, {cached} cached)", flush=True)

    generated_at = datetime.now(timezone.utc).isoformat(timespec="seconds")
    write_metadata(workdir, ROOT_CATEGORY, categories, records, version, generated_at)
    archive_path, digest = create_archive(workdir, output_dir, version, records)

    print(f"archive: {archive_path}")
    print(f"sha256: {digest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
