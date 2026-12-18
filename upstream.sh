#!/usr/bin/env bash
# The upstream compositor ships sources. river-builds publishes unofficial snapshots.

pkg_detect_latest() {
	local -a auth=()
	local api_url="https://api.github.com/repos/xifan2333/river-builds/releases?per_page=100"
	local releases version
	if [[ -n ${GITHUB_TOKEN:-} ]]; then
		auth=(-H "Authorization: Bearer ${GITHUB_TOKEN}")
	fi
	releases=$(curl -fsSL --retry 3 "${auth[@]}" "${api_url}") || return 1
	version=$(jq -r '[.[] | select(.draft == false)
		| select(.tag_name | test("^v[0-9]+\\.[0-9]+\\.[0-9]+(dev)?\\.r[0-9]+\\.g[a-f0-9]{12}$"))
		| (.tag_name | ltrimstr("v")) as $v
		| select((["river-\($v)-x86_64.tar.zst", "river-\($v)-source.tar.zst", "SHA256SUMS"] - [.assets[].name]) == [])
		| $v] | max_by(split(".r")[1] | split(".")[0] | tonumber) // empty' <<<"$releases") || return 1
	if [[ -z "${version}" ]]; then
		echo "No complete river-git-bin release found at ${api_url}" >&2
		return 1
	fi
	printf '%s\n' "${version}"
}

pkg_get_update_params() {
	local version="$1" checksum
	local filename="river-${version}-x86_64.tar.zst"
	local base="https://github.com/xifan2333/river-builds/releases/download/v${version}"
	checksum=$(curl -fsSL --retry 3 "$base/SHA256SUMS" | awk -v f="$filename" '$2 == f {print $1}') || return 1
	[[ $checksum =~ ^[a-f0-9]{64}$ ]] || return 1
	printf '%s %s %s sha256 %s\n' "$base/$filename" "$filename" "$version" "$checksum"
}

pkg_update_files() {
	local version="$3" checksum="$5"
	local pkgbuild="${PKG_DIR}/PKGBUILD"
	[[ $version =~ ^[0-9]+\.[0-9]+\.[0-9]+(dev)?\.r[0-9]+\.g[a-f0-9]{12}$ && $checksum =~ ^[a-f0-9]{64}$ ]] || return 1
	sed -i -e "s/^pkgver=.*/pkgver=${version}/" \
		-e 's/^pkgrel=.*/pkgrel=1/' \
		-e "s/^sha256sums_x86_64=.*/sha256sums_x86_64=('${checksum}')/" "${pkgbuild}"
}
