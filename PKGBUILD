# Maintainer: Tom Hale <tom at hale dot ee>
# shellcheck shell=bash disable=SC2034,SC2154,SC2164  # var unused / var not assigned / cd without || exit

_pkgname=drop-bridge
_repo=jorjanion/DropBridge

pkgname=dropbridge-bin-release-git
pkgver=1.6.0
pkgrel=1
pkgdesc='AirDrop-compatible file-transfer daemon with phone setup UI (latest Git binary release)'
arch=('x86_64')
url="https://github.com/${_repo}"
license=('MIT OR Apache-2.0')
depends=('gtk3' 'dbus')
makedepends=('git')
provides=('dropbridge')
conflicts=('dropbridge' 'dropbridge-git' 'dropbridge-bin' 'dropbridge-release-git')
source=("${pkgname}::git+https://github.com/${_repo}.git")
b2sums=('SKIP')

# Follow the latest published GitHub Release, not the latest git tag:
# upstream tags ahead of publishing (v1.7.0 is tagged but has no release
# asset yet), and the binary payload exists only on releases.
pkgver() {
  curl -fsSLI -o /dev/null -w '%{url_effective}\n' \
    "https://github.com/${_repo}/releases/latest" \
    | sed -n 's|.*/tag/v||p'
}

prepare() {
  cd "${srcdir}/${pkgname}"
  local _tag
  _tag="v${pkgver}"
  git reset --hard "${_tag}" >/dev/null
  curl -fL "https://github.com/${_repo}/releases/download/${_tag}/${_pkgname}-linux-x64.tar.gz" \
    -o "${srcdir}/${_pkgname}-linux-x64.tar.gz"
  tar xzf "${srcdir}/${_pkgname}-linux-x64.tar.gz" -C "${srcdir}/"
}

package() {
  install -Dm755 "${srcdir}/${_pkgname}" "${pkgdir}/usr/bin/${_pkgname}"
  local _resdir="${srcdir}/${pkgname}/resources/linux"
  install -Dm644 "${_resdir}/${_pkgname}.desktop" "${pkgdir}/usr/share/applications/${_pkgname}.desktop"
  install -Dm644 "${_resdir}/${_pkgname}.png" "${pkgdir}/usr/share/pixmaps/${_pkgname}.png"
  install -Dm644 "${_resdir}/${_pkgname}.xml" "${pkgdir}/usr/lib/firewalld/services/${_pkgname}.xml"
  # Upstream added LICENSE-MIT/LICENSE-APACHE after issue #8 (in tree since v1.2.7).
  # MIT is a per-instance family: install the upstream texts, not the licenses package.
  install -Dm644 "${srcdir}/${pkgname}/LICENSE-MIT" "${srcdir}/${pkgname}/LICENSE-APACHE" \
    -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}

# vim:set ts=2 sw=2 et ft=PKGBUILD:
