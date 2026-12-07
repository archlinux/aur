# Maintainer: Isaías Rodríguez <isurwars@gmail.com>
# Prebuilt binary variant: repackages the release AppImage (no Rust/Arrow/Slint compile).
pkgname=correlation-bin
_pkgname=correlation
pkgver=4.12.1
pkgrel=1
pkgdesc="Analysis tool for liquid and amorphous solid structures (prebuilt binary)"
arch=('x86_64')
url="https://github.com/Isurwars/Correlation"
license=('AGPL-3.0-only')
depends=('glibc' 'fontconfig' 'freetype2' 'libxcb' 'vulkan-icd-loader')
provides=("${_pkgname}=${pkgver}")
conflicts=("${_pkgname}")
options=('!strip')
source=("Correlation-${pkgver}-x86_64.AppImage::${url}/releases/download/v${pkgver}/Correlation_Analysis_Tool-x86_64.AppImage"
        "${_pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
noextract=("Correlation-${pkgver}-x86_64.AppImage")
sha256sums=('5ff1da779ebbfc6b022d4bed388828840828ee4d1ba2d2ff686348fce78b8808' 'efd1642ba6c55dccc2d15f9c5c05145b8d181b7ccc067801442bf0cd2765e308')

prepare() {
  chmod +x "Correlation-${pkgver}-x86_64.AppImage"
  "./Correlation-${pkgver}-x86_64.AppImage" --appimage-extract >/dev/null
}

package() {
  install -d "${pkgdir}/opt/${_pkgname}" "${pkgdir}/usr/bin"
  cp -a squashfs-root/. "${pkgdir}/opt/${_pkgname}/"
  chmod -R u+rwX,go+rX,go-w "${pkgdir}/opt/${_pkgname}"
  ln -s "/opt/${_pkgname}/AppRun" "${pkgdir}/usr/bin/${_pkgname}"
  install -Dm644 "Correlation-${pkgver}/packaging/correlation.desktop" \
    "${pkgdir}/usr/share/applications/${_pkgname}.desktop"
  install -Dm644 squashfs-root/correlation.png \
    "${pkgdir}/usr/share/pixmaps/${_pkgname}.png"
  install -Dm644 "Correlation-${pkgver}/LICENSE" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
