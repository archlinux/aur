#!/bin/sh
set -eu

version="${TANGLED_VERSION:-0.1.0}"
version="${version#v}"
dir="${TANGLED_INSTALL_DIR:-$HOME/.local/bin}"
base="https://tangled.org/tangled.org/core/tags/cli-v$version/download"

fail() {
	echo "error: $*" >&2
	exit 1
}

case "$(uname -s)-$(uname -m)" in
Linux-x86_64 | Linux-amd64) target=x86_64-linux ;;
Darwin-arm64 | Darwin-aarch64) target=aarch64-darwin ;;
*) fail "there is no release for $(uname -s) $(uname -m); install with nix instead: nix profile install git+https://tangled.org/tangled.org/core#cli" ;;
esac

if command -v curl >/dev/null 2>&1; then
	fetch() { curl --fail --silent --show-error --location --output "$2" "$1"; }
elif command -v wget >/dev/null 2>&1; then
	fetch() { wget --quiet --output-document "$2" "$1"; }
else
	fail "install curl or wget first"
fi

if command -v sha256sum >/dev/null 2>&1; then
	checksum() { sha256sum "$1" | cut -d ' ' -f 1; }
elif command -v shasum >/dev/null 2>&1; then
	checksum() { shasum -a 256 "$1" | cut -d ' ' -f 1; }
else
	fail "install sha256sum or shasum first"
fi

name="tangled-v$version-$target"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT INT TERM

echo "downloading tangled $version for $target"
fetch "$base/$name.tar.gz" "$tmp/$name.tar.gz" || fail "could not download $base/$name.tar.gz"
fetch "$base/$name.tar.gz.sha256" "$tmp/$name.tar.gz.sha256" || fail "could not download $base/$name.tar.gz.sha256"

expected="$(cut -d ' ' -f 1 <"$tmp/$name.tar.gz.sha256")"
actual="$(checksum "$tmp/$name.tar.gz")"
[ "$expected" = "$actual" ] || fail "the checksum of $name.tar.gz does not match"

tar -xzf "$tmp/$name.tar.gz" -C "$tmp"
mkdir -p "$dir"
cp "$tmp/$name/bin/tangled" "$dir/tangled.tmp"
chmod 755 "$dir/tangled.tmp"
mv "$dir/tangled.tmp" "$dir/tangled"

echo "installed $("$dir/tangled" --version) to $dir/tangled"
case ":$PATH:" in
*":$dir:"*) ;;
*) echo "$dir is not on your PATH, add it with: export PATH=\"$dir:\$PATH\"" ;;
esac
