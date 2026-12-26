# Maintainer: Yakov Till <yakov.till@gmail.com>

pkgname=magika-bin
pkgver=2.0.0rc.1
pkgrel=1
pkgdesc='Fast and accurate AI-powered file content type detection (prebuilt Rust CLI)'
arch=('x86_64' 'aarch64')
url='https://github.com/google/magika'
license=('Apache-2.0')
depends=('glibc' 'libgcc')
provides=('magika' 'magika-cli')
conflicts=('magika' 'magika-cli')
# Upstream ships the release binary with its symbol tables; makepkg's default
# strip removes them without touching the program data. Nothing here is built
# by makepkg, so a debug split would only carry someone else's symbols.
options=('!debug')

# Upstream tags CLI releases as cli/v2.0.0-rc.1, a form pkgver cannot hold
# because of the hyphen; the tag is rebuilt from pkgver. The go/* and python-*
# tags in the same repository are other artifacts, not CLI releases.
_tag="cli/v$(printf '%s' "${pkgver}" | sed -E 's/^([0-9.]+)([a-z]+\.)/\1-\2/')"

# Upstream's asset filenames carry no version, so the makepkg alias adds one:
# otherwise a version bump would resolve to the previous version's cached file.
source=("magika-${pkgver}-LICENSE::https://raw.githubusercontent.com/google/magika/${_tag}/LICENSE")
source_x86_64=("magika-cli-${pkgver}-x86_64-unknown-linux-gnu.tar.xz::https://github.com/google/magika/releases/download/${_tag}/magika-cli-x86_64-unknown-linux-gnu.tar.xz")
source_aarch64=("magika-cli-${pkgver}-aarch64-unknown-linux-gnu.tar.xz::https://github.com/google/magika/releases/download/${_tag}/magika-cli-aarch64-unknown-linux-gnu.tar.xz")
sha256sums=('58d1e17ffe5109a7ae296caafcadfdbe6a7d176f0bc4ab01e12a689b0499d8bd')
sha256sums_x86_64=('a24668c03a5cc591356d6658933d94907bff589972c1804b78d877e19168a0bf')
sha256sums_aarch64=('6d14a91e60e7d0ac34cd5f4501c8e72210145610bcfe64efc41b9bb020eab47b')

case "${CARCH}" in
  aarch64) _platform=aarch64-unknown-linux-gnu ;;
  *)       _platform=x86_64-unknown-linux-gnu ;;
esac

latestver() {
  # Only the cli/v tag stream is this package; the repository's go/* and
  # python-* tags are different artifacts. vercmp ranks a pre-release below the
  # stable release it leads up to, which plain sort -V does the other way
  # around, so the suffix is carried through '~' - the one character that puts
  # a version before its base in sort -V - and dropped again for pkgver.
  git ls-remote --tags --refs "https://github.com/google/magika.git" 'cli/v*' |
    sed -nE 's|^[0-9a-f]+[[:space:]]+refs/tags/cli/v([0-9]+(\.[0-9]+)+(-[a-z]+\.[0-9]+)?)$|\1|p' |
    sed -E 's/^([0-9.]+)-([a-z]+\.[0-9]+)$/\1~\2/' |
    sort -V | tail -1 | tr -d '~'
}

check() {
  local _binary="${srcdir}/magika-cli-${_platform}/magika"

  [[ "$("${_binary}" --version)" == "magika ${_tag#cli/v} "* ]] ||
    { echo "error: ${_binary} does not report version ${_tag#cli/v}" >&2; exit 1; }

  printf '#!/bin/sh\necho hello\n' > "${srcdir}/check.sh"
  # A HOME inside srcdir keeps the runtime's probe cache out of the builder's home.
  local _result
  _result=$(HOME="${srcdir}/check-home" "${_binary}" --jsonl "${srcdir}/check.sh") ||
    { echo "error: ${_binary} failed to classify a file" >&2; exit 1; }
  grep -q '"label":"shell"' <<< "${_result}" ||
    { echo "error: ${_binary} classified a shell script as ${_result}" >&2; exit 1; }
}

package() {
  install -Dm755 "${srcdir}/magika-cli-${_platform}/magika" "${pkgdir}/usr/bin/magika"
  install -Dm644 "${srcdir}/magika-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
