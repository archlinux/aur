# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=synkopa-bin
_pkgname=synkopa
pkgver=0.9.59
pkgrel=1
pkgdesc="Pattern-based digital audio workstation with channel rack, piano roll and vocal tuning"
arch=('x86_64')
url="https://github.com/miskibin/synkopa"
license=('AGPL-3.0-only')
depends=('alsa-lib' 'gtk3' 'webkit2gtk-4.1')
optdepends=('lilv: LV2 plugin support')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
source=("${_pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/miskibin/synkopa/v${pkgver}/LICENSE")
source_x86_64=("${_pkgname}-${pkgver}-x86_64.deb::${url}/releases/download/v${pkgver}/Synkopa_${pkgver}_amd64.deb")
noextract=("${_pkgname}-${pkgver}-x86_64.deb")
sha256sums=('0d96a4ff68ad6d4b6f1f30f713b18d5184912ba8dd389f86aa7710db079abcb0')
sha256sums_x86_64=('9bf075dbe2f73631f4c9166b8b7a31b9c1b0c5c65cee5ed1641f0d3f9c622739')

package() {
  bsdtar -xOf "${_pkgname}-${pkgver}-${CARCH}.deb" 'data.tar.*' | bsdtar -xpf - -C "${pkgdir}"
  mv "${pkgdir}/usr/bin/wave-app" "${pkgdir}/usr/bin/synkopa"
  local _size
  for _size in 32x32 128x128 256x256@2; do
    mv "${pkgdir}/usr/share/icons/hicolor/${_size}/apps/wave-app.png" \
      "${pkgdir}/usr/share/icons/hicolor/${_size}/apps/synkopa.png"
  done
  sed -i -e 's/^Exec=wave-app$/Exec=synkopa/' -e 's/^Icon=wave-app$/Icon=synkopa/' \
    -e 's/^Categories=$/Categories=AudioVideo;Audio;Midi;/' \
    -e 's/^Comment=.*/Comment=Digital audio workstation/' "${pkgdir}/usr/share/applications/Synkopa.desktop"
  find "${pkgdir}" -type d -exec chmod 755 {} +
  install -Dm644 "${_pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
