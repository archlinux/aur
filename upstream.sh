#!/usr/bin/env bash

pkg_detect_latest() {
	local -a auth=()
	if [[ -n "${GITHUB_TOKEN:-}" ]]; then
		auth=(-H "Authorization: Bearer ${GITHUB_TOKEN}")
	fi
	curl -fsSL --retry 3 "${auth[@]}" https://api.github.com/repos/vinput-universe/vremote/releases/latest |
		jq -er '.tag_name | select(test("^v[0-9]+\\.[0-9]+\\.[0-9]+$")) | ltrimstr("v")'
}

pkg_get_update_params() {
	local version="$1" checksum
	local base_url="https://github.com/vinput-universe/vremote/releases/download/v${version}"
	local filename="vremote-${version}-1-x86_64.pkg.tar.zst"

	checksum="$(curl -fsSL --retry 3 "${base_url}/SHA256SUMS" |
		awk -v name="${filename}" '$2 == name {print $1}')" || return 1
	if [[ ! "${checksum}" =~ ^[0-9a-f]{64}$ ]]; then
		echo "Missing or invalid SHA256 for ${filename}" >&2
		return 1
	fi
	printf '%s %s %s sha256 %s\n' "${base_url}/${filename}" "${filename}" "${version}" "${checksum}"
}

pkg_update_files() {
	local version="$3" checksum="$5"
	sed -i -e "s/^pkgver=.*/pkgver=${version}/" \
		-e 's/^pkgrel=.*/pkgrel=1/' \
		-e "s/^sha256sums_x86_64=.*/sha256sums_x86_64=('${checksum}')/" \
		"${PKG_DIR}/PKGBUILD"
}
