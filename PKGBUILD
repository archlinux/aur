# Maintainer: hnacho <hnacho@proton.me>
pkgname=helion-slides-bin
_name=helion-slides
_app=Helion-Slides
_id=io.github.exo273.HelionSlides
_tag=1.0.0-rc.38
pkgver=1.0.0rc38
pkgrel=1
pkgdesc="Native presentation editor built with Rust, GTK 4 and libadwaita (official AppImage)"
arch=('x86_64' 'aarch64')
url="https://github.com/exo273/helion-suite"
license=('AGPL-3.0-only')
provides=("${_name}=${pkgver}")
conflicts=("${_name}" "${_name}-git")
options=('!strip' '!debug')

source_x86_64=("${_app}-${_tag}-x86_64.AppImage::${url}/releases/download/v${_tag}/${_app}-${_tag}-x86_64.AppImage")
source_aarch64=("${_app}-${_tag}-aarch64.AppImage::${url}/releases/download/v${_tag}/${_app}-${_tag}-aarch64.AppImage")
sha256sums_x86_64=('ac8101f9e6da081970083677d03edc13d259cf4304f5a7fe0390d14265b944d8')
sha256sums_aarch64=('0b2de96d76f1bd454196f68ba64b24b8bd023fe1ceb517f7379afe89b0be9ae5')

prepare() {
  chmod +x "${srcdir}/${_app}-${_tag}-${CARCH}.AppImage"
  (cd "${srcdir}" && "./${_app}-${_tag}-${CARCH}.AppImage" --appimage-extract >/dev/null)
}

package() {
  install -d "$pkgdir/opt/${_name}"
  cp -a "${srcdir}/squashfs-root/." "$pkgdir/opt/${_name}/"

  install -Dm644 "${srcdir}/squashfs-root/${_id}.desktop" \
    "$pkgdir/usr/share/applications/${_id}.desktop"
  install -Dm644 "${srcdir}/squashfs-root/${_id}.svg" \
    "$pkgdir/usr/share/icons/hicolor/scalable/apps/${_id}.svg"

  install -d "$pkgdir/usr/bin"
  ln -s "/opt/${_name}/AppRun" "$pkgdir/usr/bin/${_name}"

  install -Dm644 "${srcdir}/squashfs-root/share/licenses/${_name}/LICENSE" \
    "$pkgdir/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "${srcdir}/squashfs-root/share/licenses/${_name}/THIRD_PARTY_NOTICES.md" \
    "$pkgdir/usr/share/licenses/${pkgname}/THIRD_PARTY_NOTICES.md"
}
