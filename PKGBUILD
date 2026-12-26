# Maintainer: Luis Martinez <aur at lmartinez dot dev>
# Contributor: rina <me@rina.icu>
# Contributor: devome <evinedeng@hotmail.com>
# Contributor: hifter <musejinggai@outlook.com>

_pkgname="crosspaste"
pkgname="${_pkgname}-desktop-bin"
pkgver=3.0.0.3190
_mver="${pkgver%.*}"
_pver="${pkgver##*.}"
pkgrel=2
pkgdesc="Universal Pasteboard Across Devices"
provides=("${_pkgname}-desktop")
conflicts=("${_pkgname}-desktop")
arch=(x86_64 aarch64)
url="https://github.com/crosspaste/crosspaste-desktop"
license=("AGPL-3.0-or-later")
source_x86_64=("$pkgname-$pkgver-x86_64.tar.gz::$url/releases/download/$pkgver/${_pkgname}-${_mver}-linux-x86_64.tar.gz")
source_aarch64=("$pkgname-$pkgver-aarch64.tar.gz::$url/releases/download/$pkgver/${_pkgname}-${_mver}-linux-arm64.tar.gz")
sha256sums_x86_64=('b777964d16513e40d13916a555c133d61dda5c27d0b77329c6dac0ccf3acb063')
sha256sums_aarch64=('d7b1bd82bd8f522547eea8e86060a72edb5fea19ccc939771bae26adffbdab42')

_arch_x86_64=x86_64
_arch_aarch64=arm64
_target="_arch_${CARCH}"

_srcdir="${_pkgname}-${_mver}-linux-${!_target}"

prepare() {
  sed -E \
    -e "s|Exec=.*|Exec=/usr/bin/${_pkgname}|g" \
    -e "s|Categories=.*|Categories=GTK;Gnome;Utility;|" \
    -i "${_srcdir}/share/applications/com.${_pkgname}.desktop.desktop"
}

package() {
  install -dm755 "${pkgdir}/opt" "${pkgdir}/usr/bin"
  cp -r --preserve=mode "${_srcdir}" "${pkgdir}/opt/${_pkgname}"
  ln -s "/opt/${_pkgname}/bin/${_pkgname}" "${pkgdir}/usr/bin/${_pkgname}"
  mv "${pkgdir}/opt/${_pkgname}/share" "${pkgdir}/usr"
}
