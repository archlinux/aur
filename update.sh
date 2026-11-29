#!/usr/bin/env bash
set -euo pipefail

cd -- "$(dirname -- "${BASH_SOURCE[0]}")"

for command in curl flock jq makepkg sed sha256sum tar vercmp; do
  command -v "$command" >/dev/null 2>&1 || {
    printf 'Missing required command: %s\n' "$command" >&2
    exit 1
  }
done

exec {lock_fd}< .
flock -x "$lock_fd"

current_version="$(sed -n 's/^pkgver=//p' PKGBUILD)"
[[ "$current_version" =~ ^[0-9]+(\.[0-9]+)*$ ]] || {
  printf 'Cannot read pkgver from PKGBUILD\n' >&2
  exit 1
}

temp_dir="$(mktemp -d ./.update.XXXXXXXX)"
trap 'rm -rf -- "$temp_dir"' EXIT
curl_args=(--proto '=https' --tlsv1.2 --fail --location --silent --show-error)

printf 'Checking GigaCode CLI releases...\n'
curl "${curl_args[@]}" --retry 3 --max-time 30 \
  'https://gigacode.ru/jarvis/versions' --output "$temp_dir/versions.json"

release="$(jq -er '
  map(select(.type == "CLI_LINUX" and (.version | test("^[0-9]+(\\.[0-9]+)*$"))))
  | max_by(.version | split(".") | map(tonumber))
  | select(.download | type == "string" and length > 0)
  | [.version, .download] | @tsv
' "$temp_dir/versions.json")" || {
  printf 'Cannot determine the latest Linux CLI release\n' >&2
  exit 1
}
IFS=$'\t' read -r latest_version download_url <<< "$release"

archive="gigacode-cli-linux-${latest_version}.tar.gz"
expected_url="https://gigacode.ru/plugins/${archive}"
[[ "$download_url" == "$expected_url" ]] || {
  printf 'Upstream download URL changed: %s\nUpdate PKGBUILD manually.\n' "$download_url" >&2
  exit 1
}

printf 'Current: %s\nLatest:  %s\n' "$current_version" "$latest_version"
case "$(vercmp "$latest_version" "$current_version")" in
  0) printf 'Already up to date.\n'; exit 0 ;;
  -1) printf 'Upstream version is older than PKGBUILD; refusing to downgrade.\n' >&2; exit 1 ;;
esac

if ! grep -q '^pkgrel=' PKGBUILD || ! grep -q '^sha256sums=' PKGBUILD; then
  printf 'Cannot find pkgrel or sha256sums in PKGBUILD\n' >&2
  exit 1
fi

archive_is_valid() {
  tar -tzf "$1" > "$temp_dir/archive.list" 2>/dev/null &&
    grep -Eq '^(\./)?gigacode/bin/gigacode$' "$temp_dir/archive.list" &&
    grep -Eq '^(\./)?gigacode/runtime/node/bin/node$' "$temp_dir/archive.list"
}

if [[ ! -f "$archive" ]] || ! archive_is_valid "$archive"; then
  partial="${archive}.part"
  max_attempts="${MAX_ATTEMPTS:-100}"
  [[ "$max_attempts" =~ ^[1-9][0-9]*$ ]] || {
    printf 'MAX_ATTEMPTS must be a positive integer\n' >&2
    exit 1
  }

  if [[ ! -f "$partial" ]] || ! archive_is_valid "$partial"; then
    printf 'Downloading %s...\n' "$download_url"
    for (( attempt = 1; attempt <= max_attempts; attempt++ )); do
      curl_status=0
      curl "${curl_args[@]}" --continue-at - --max-time 300 \
        "$download_url" --output "$partial" || curl_status=$?
      case "$curl_status" in
        0)
          if archive_is_valid "$partial"; then
            break
          fi
          printf 'Downloaded archive is invalid; restarting download.\n' >&2
          mv -- "$partial" "$temp_dir/invalid.part"
          ;;
        33)
          printf 'Server rejected the saved offset; restarting download.\n' >&2
          mv -- "$partial" "$temp_dir/invalid.part"
          ;;
        *)
          printf 'Download interrupted (attempt %s/%s).\n' "$attempt" "$max_attempts" >&2
          ;;
      esac
      if (( attempt == max_attempts )); then
        printf 'Download incomplete. Run update.sh again to retry.\n' >&2
        exit 1
      fi
      sleep 1
    done
  fi
  mv -- "$partial" "$archive"
fi

checksum="$(sha256sum "$archive")"
checksum="${checksum%% *}"
printf 'SHA-256: %s\n' "$checksum"

sed \
  -e "s/^pkgver=.*/pkgver=${latest_version}/" \
  -e 's/^pkgrel=.*/pkgrel=1/' \
  -e "s/^sha256sums=.*/sha256sums=('${checksum}')/" \
  PKGBUILD > "$temp_dir/PKGBUILD"
(cd "$temp_dir" && makepkg --printsrcinfo > .SRCINFO)

mv -- "$temp_dir/PKGBUILD" PKGBUILD
mv -- "$temp_dir/.SRCINFO" .SRCINFO
printf 'Updated PKGBUILD and .SRCINFO to %s.\n' "$latest_version"
