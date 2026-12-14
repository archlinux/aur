# Maintainer: Isaías Rodríguez <isurwars@gmail.com>
# Prebuilt binary variant: repackages the release AppImage (no Rust/Arrow/Slint compile).
pkgname=correlation-bin
_pkgname=correlation
pkgver=5.0.0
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
sha256sums=('e0a709ba25e7da4646eda756411f9f231776c1ebfe5a288c897c7b0630b0b8d6' 'c0e9617bb291bace9fcbe16c727985e6610239cc480cc091f678584f5fbd657b')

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
