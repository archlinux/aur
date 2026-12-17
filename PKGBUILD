# Maintainer: Miguel Regueiro <miguelpr4242@gmail.com>

pkgname=enzo-bin
_pkgname=enzo
pkgver=1.4.0
pkgrel=1
pkgdesc='Terminal video player with a graphical interface (prebuilt portable binary)'
arch=('x86_64' 'aarch64')
url='https://github.com/MiguelRegueiro/enzo'
license=('MIT AND LGPL-2.1-or-later AND BSD-2-Clause')
depends=(
  'freetype2'
  'fribidi'
  'gcc-libs'
  'glibc'
  'gnutls'
  'harfbuzz'
  'hicolor-icon-theme'
  'libpulse'
  'xz'
  'zlib'
)
provides=("${_pkgname}=${pkgver}")
conflicts=('enzo')
_release_url="${url}/releases/download/v${pkgver}"
source_x86_64=("${_release_url}/${_pkgname}-${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${_release_url}/${_pkgname}-${pkgver}-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('1f22dab9fb0e9d6037df727b4c02331ff32dde8b7a4d96003fa5c94a9efb207e')
sha256sums_aarch64=('7aac6c94c3686a5edaf7461e0f26f9ec41444bc6ad098e4976a56ad7fb90b5f1')

package() {
  cd "${_pkgname}-${pkgver}-${CARCH}-unknown-linux-gnu"
  install -Dm755 "${_pkgname}" "${pkgdir}/usr/bin/${_pkgname}"
  install -Dm644 README.md CHANGELOG.md THIRD_PARTY_NOTICES.md \
    -t "${pkgdir}/usr/share/doc/${_pkgname}"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 LICENSES/* -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "share/${_pkgname}.desktop" \
    "${pkgdir}/usr/share/applications/${_pkgname}.desktop"

  local size
  for size in 48 128 256 512; do
    install -Dm644 \
      "share/icons/hicolor/${size}x${size}/apps/${_pkgname}.png" \
      "${pkgdir}/usr/share/icons/hicolor/${size}x${size}/apps/${_pkgname}.png"
  done
}
