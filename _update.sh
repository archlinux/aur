#!/usr/bin/env bash

set -euo pipefail

script_dir=$(dirname "$(readlink -f "$0")")
release_url="https://assets.lbkrs.com/github/release/longbridge-desktop/stable"
latest_json_url="${release_url}/latest.json"

cd "${script_dir}"

# The commit is embedded in the tarball name, not a separate manifest field.
if ! release=$(curl -fsSL "${latest_json_url}" | jq -er '
  .version as $version
  | [ .assets[]
      | (.name | capture("^longbridge-v(?<version>[0-9]+[.][0-9]+[.][0-9]+)-g(?<commit>[0-9a-f]{7,40})-linux-x86_64[.]tar[.]gz$")) as $file
      | select($file.version == $version)
      | {commit: $file.commit, sha256}
    ]
  | select(length == 1)
  | .[0]
  | select(.sha256 | strings | test("\\A[0-9a-f]{64}\\z"))
  | [$version, .commit, .sha256] | @tsv
'); then
  printf 'Failed to determine the Linux x86_64 release from %s\n' "${latest_json_url}" >&2
  exit 1
fi
IFS=$'\t' read -r latest_version latest_commit latest_sha256 <<<"${release}"

source ./PKGBUILD

next_pkgrel=1
if [[ "${pkgver}" == "${latest_version}" ]]; then
  if [[ "${_commit}" == "${latest_commit}" && "${sha256sums[0]}" == "${latest_sha256}" ]]; then
    printf 'Already up to date: %s (g%s)\n' "${pkgver}" "${_commit}"
    exit 0
  fi
  # Upstream rebuilt the same version.
  next_pkgrel=$((pkgrel + 1))
elif [[ $(vercmp "${latest_version}" "${pkgver}") == -1 ]]; then
  printf 'Refusing to downgrade from %s to %s\n' "${pkgver}" "${latest_version}" >&2
  exit 1
fi

# Stage both files so a failed makepkg run leaves the working tree intact.
tmpdir=$(mktemp -d .update.XXXXXXXX)
trap 'rm -rf -- "${tmpdir}"' EXIT

sed -E \
  -e "s/^pkgver=.*/pkgver=${latest_version}/" \
  -e "s/^_commit=.*/_commit=${latest_commit}/" \
  -e "s/^pkgrel=.*/pkgrel=${next_pkgrel}/" \
  -e "s/^sha256sums=\\('[0-9a-f]{64}'/sha256sums=('${latest_sha256}'/" \
  PKGBUILD >"${tmpdir}/PKGBUILD"

(
  cd "${tmpdir}"
  makepkg --printsrcinfo >.SRCINFO
  # Fail before replacing either file if the PKGBUILD layout has changed.
  archive="longbridge-v${latest_version}-g${latest_commit}-linux-x86_64.tar.gz"
  if ! grep -Fqx $'\tsource = '"${release_url}/${archive}" .SRCINFO ||
     ! grep -Fqx $'\tsha256sums = '"${latest_sha256}" .SRCINFO; then
    printf 'Generated .SRCINFO does not match the release manifest.\n' >&2
    exit 1
  fi
)
mv "${tmpdir}/PKGBUILD" "${tmpdir}/.SRCINFO" .

printf 'Updated: %s-%s (g%s) -> %s-%s (g%s)\n' \
  "${pkgver}" "${pkgrel}" "${_commit}" "${latest_version}" "${next_pkgrel}" "${latest_commit}"
