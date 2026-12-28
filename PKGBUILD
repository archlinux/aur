# Maintainer: guglovich <guglovich164@gmail.com>
# Created with assistance from DeepSeek V4.1 Flash.
# Prebuilt AppImage bundle from the upstream release: the whole extracted
# AppDir goes to /opt (it resolves its plugins and resources relative to the
# executable), /usr/bin/opencadstudio is the launcher.
pkgname=opencadstudio-appimage-bin
pkgver=2026.53.0
pkgrel=1
pkgdesc="A CAD application built with Rust — 2D/3D drawing, DWG/DXF support, and GPU-accelerated rendering (prebuilt AppImage)"
arch=('x86_64' 'aarch64')
url="https://github.com/HakanSeven12/OpenCADStudio"
license=('GPL-3.0-only')
depends=('glibc' 'gcc-libs' 'hicolor-icon-theme' 'wayland')
provides=('opencadstudio')
conflicts=('opencadstudio' 'opencadstudio-bin')
makedepends=('squashfs-tools')
options=('!strip' '!debug')

source_x86_64=("OpenCADStudio-v${pkgver%.*}-linux-x86_64.AppImage::${url}/releases/download/v${pkgver%.*}/OpenCADStudio-v${pkgver%.*}-linux-x86_64.AppImage"
              "LICENSE::${url}/raw/v${pkgver%.*}/LICENSE")
sha256sums_x86_64=('f46e061359345ea916d5f45f76e6c53cfd4c183c5129f47853d1e0ebb782703d'
                   '3972dc9744f6499f0f9b2dbf76696f2ae7ad8af9b23dde66d6af86c9dfb36986')
source_aarch64=("OpenCADStudio-v${pkgver%.*}-linux-aarch64.AppImage::${url}/releases/download/v${pkgver%.*}/OpenCADStudio-v${pkgver%.*}-linux-aarch64.AppImage"
                "LICENSE::${url}/raw/v${pkgver%.*}/LICENSE")
sha256sums_aarch64=('55a66beb5b263b5e4d8d85c6cafaa6b76de8cd212fcf01664a01a3e668b54e61'
                    '3972dc9744f6499f0f9b2dbf76696f2ae7ad8af9b23dde66d6af86c9dfb36986')

prepare() {
  local _appimage
  _appimage=$(ls "${srcdir}"/OpenCADStudio-v*-linux-*.AppImage)
  cp -L "$_appimage" "${srcdir}/real-appimage"
  chmod +x "${srcdir}/real-appimage"
  "${srcdir}/real-appimage" --appimage-extract >/dev/null 2>&1
}

package() {
  install -d "${pkgdir}/opt/${pkgname}"
  cp -a "${srcdir}/squashfs-root/." "${pkgdir}/opt/${pkgname}/"
  # the AppDir carries empty icon/pixmap/lib stubs; pacman does not need them
  find "${pkgdir}/opt/${pkgname}" -type d -empty -delete

  install -d "${pkgdir}/usr/bin"
  ln -s "/opt/${pkgname}/usr/bin/OpenCADStudio" "${pkgdir}/usr/bin/opencadstudio"

  # desktop entry: use the launcher name, not the internal AppRun target
  install -Dm644 "${srcdir}/squashfs-root/io.github.HakanSeven12.OpenCadStudio.desktop" \
      "${pkgdir}/usr/share/applications/io.github.HakanSeven12.OpenCadStudio.desktop"
  sed -i 's|^Exec=OpenCADStudio|Exec=opencadstudio|' \
      "${pkgdir}/usr/share/applications/io.github.HakanSeven12.OpenCadStudio.desktop"

  # icons shipped inside the AppDir
  local _icon
  while IFS= read -r -d '' _icon; do
      install -Dm644 "${_icon}" "${pkgdir}/usr/share/icons/${_icon#${srcdir}/squashfs-root/usr/share/icons/}"
  done < <(find "${srcdir}/squashfs-root/usr/share/icons" -type f -print0)

  install -Dm644 "${srcdir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
