#!/usr/bin/env bash

set -euo pipefail

release_url='https://github.com/barrulus/biri/releases/download/development'
arch_package='biri-arch-x86_64.pkg.tar.zst'
script_dir="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
pkgbuild="${script_dir}/PKGBUILD"

die() {
    printf 'Error: %s\n' "$*" >&2
    exit 1
}

for command in curl jq awk; do
    command -v "$command" >/dev/null 2>&1 || die "$command is required"
done

metadata="$(curl --fail --silent --show-error --location "${release_url}/source.json")" ||
    die 'could not download source.json'
sums="$(curl --fail --silent --show-error --location "${release_url}/SHA256SUMS")" ||
    die 'could not download SHA256SUMS'

version="$(jq -er '.version | strings' <<<"$metadata")" ||
    die 'source.json has no valid version'
timestamp="$(jq -er '.timestamp | tostring' <<<"$metadata")" ||
    die 'source.json has no valid timestamp'
commit="$(jq -er '.commit | strings' <<<"$metadata")" ||
    die 'source.json has no valid commit'

[[ "$version" =~ ^[[:alnum:]_.+]+$ ]] || die "invalid upstream version: $version"
[[ "$timestamp" =~ ^[0-9]{14}$ ]] || die "invalid release timestamp: $timestamp"
[[ "$commit" =~ ^[[:xdigit:]]{40}$ ]] || die 'invalid commit hash'
pkgver="${version}.r${timestamp}.g${commit:0:7}"
pkgver="${pkgver,,}"

package_hash="$(
    awk -v asset="$arch_package" '
        {
            filename = $2
            sub(/^\*/, "", filename)
            if (filename == asset) {
                hash = $1
                count++
            }
        }
        END {
            if (count != 1) {
                exit 1
            }
            print hash
        }
    ' <<<"$sums"
)" || die "SHA256SUMS has no unique entry for $arch_package"
[[ "$package_hash" =~ ^[[:xdigit:]]{64}$ ]] || die "invalid SHA-256 for $arch_package"
package_hash="${package_hash,,}"

[[ -f "$pkgbuild" ]] || die "PKGBUILD not found: $pkgbuild"
source_line='("${pkgname}-${pkgver}.pkg.tar.zst::'"${release_url}/${arch_package}"'")'
sum_line="('$package_hash')"
temporary="$(mktemp "${pkgbuild}.XXXXXX")"
trap 'rm -f -- "$temporary"' EXIT

awk \
    -v pkgver="$pkgver" \
    -v source_line="$source_line" \
    -v sum_line="$sum_line" '
    /^pkgver=/ {
        print "pkgver=" pkgver
        pkgver_count++
        next
    }
    /^source=/ {
        print "source=" source_line
        source_count++
        next
    }
    /^sha256sums=/ {
        print "sha256sums=" sum_line
        sums_count++
        next
    }
    { print }
    END {
        if (pkgver_count != 1 || source_count != 1 || sums_count != 1) {
            exit 1
        }
    }
' "$pkgbuild" >"$temporary" || die 'expected exactly one pkgver, source, and sha256sums field'

if cmp -s "$pkgbuild" "$temporary"; then
    printf 'PKGBUILD is already up to date (pkgver=%s)\n' "$pkgver"
    exit 0
fi

chmod --reference="$pkgbuild" "$temporary"
mv -- "$temporary" "$pkgbuild"
printf 'Updated PKGBUILD: pkgver=%s, sha256=%s\n' "$pkgver" "$package_hash"
