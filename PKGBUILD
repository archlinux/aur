# Maintainer: Isaías Rodríguez <isurwars@gmail.com>
# Prebuilt binary variant: repackages the release AppImage (no Rust/Arrow/Slint compile).
pkgname=correlation-bin
_pkgname=correlation
pkgver=4.13.1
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
sha256sums=('63fb3c48db0ac241a03a0ed0fb1e97102eaaa6ca8d54015abe906502dc306968' 'cf8bdace6770dd1b969c6b5da157758c803a4d09c7bdb41b4b48a004abe60aa6')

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
