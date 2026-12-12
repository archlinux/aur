#!/usr/bin/env bash
set -euo pipefail

pkgname=rift-bin
_realname=rift
url=https://riftforeve.online/download.html
cd "$(dirname "$0")"

# --- Current version ---
current_ver="$(grep '^pkgver=' PKGBUILD | head -1 | cut -d= -f2)"
current_rel="$(grep '^pkgrel=' PKGBUILD | head -1 | cut -d= -f2)"

echo "Current version: ${current_ver}-${current_rel}"

# --- Fetch latest version from download page ---
latest_ver=$(curl -sL "$url" \
  | grep -oP 'Version \K[\d.]+' \
  | grep -E '^6\.' \
  | head -1)

if [[ -z "$latest_ver" ]]; then
  echo "ERROR: Could not determine latest version from $url"
  exit 1
fi

echo "Latest version:  $latest_ver"

if [[ "$latest_ver" == "$current_ver" ]]; then
  echo "Already up to date."
  exit 0
fi

# --- Download new deb and compute sha256 ---
tmpdeb=$(mktemp)
trap 'rm -f "$tmpdeb"' EXIT

curl -sL -o "$tmpdeb" "https://riftforeve.online/download/debian/${_realname}_${latest_ver}_amd64.deb"
new_sha256=$(sha256sum "$tmpdeb" | awk '{print $1}')

# --- Bump pkgrel if same major version, else reset ---
if [[ "$current_ver" =~ ^6\. ]]; then
  new_rel=$current_rel
else
  new_rel=1
fi

# --- Update PKGBUILD ---
sed -i "s/^pkgver=.*/pkgver=${latest_ver}/" PKGBUILD
sed -i "s/^pkgrel=.*/pkgrel=${new_rel}/" PKGBUILD
sed -i "s|source=.*|source=(\"https://riftforeve.online/download/debian/${_realname}_${latest_ver}_amd64.deb\")|" PKGBUILD
sed -i "s|^sha256sums=.*|sha256sums=('${new_sha256}')|" PKGBUILD

# --- Update .SRCINFO ---
sed -i "s/pkgver =.*/pkgver = ${latest_ver}/" .SRCINFO
sed -i "s/pkgrel =.*/pkgrel = ${new_rel}/" .SRCINFO
sed -i "s|source = .*|source = https://riftforeve.online/download/debian/${_realname}_${latest_ver}_amd64.deb|" .SRCINFO
sed -i "s|sha256sums = .*|sha256sums = ${new_sha256}|" .SRCINFO

# --- Commit ---
git add PKGBUILD .SRCINFO
git commit -m "update to ${latest_ver}-${new_rel}"

echo "Committed ${pkgname} ${latest_ver}-${new_rel}."
