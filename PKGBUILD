pkgname=disc-image-studio-rust-appimage
pkgver=0.1.1
pkgrel=1
pkgdesc="Linux-native physical disc image generator, calibration wizard, and safe burning tool"
arch=('x86_64')
url="https://github.com/IMEXOQQ/DiscImageStudioLinuxRust"
license=('custom:none')
depends=('fuse2' 'zlib' 'hicolor-icon-theme')
provides=('disc-image-studio-rust')
conflicts=('disc-image-studio-rust')
options=('!strip' '!debug')
_appimage="DiscImageStudio-${pkgver}-x86_64.AppImage"
source=("${_appimage}::${url}/releases/download/v${pkgver}/${_appimage}")
sha256sums=('107988439b5da421e546eb9d12de79ce561d6827f1a5f7a7b2017016e3bdf783')

prepare() {
  chmod +x "${_appimage}"
  ./"${_appimage}" --appimage-extract
}

package() {
  # Установка самого AppImage
  install -Dm755 "${_appimage}" "${pkgdir}/opt/${pkgname}/${_appimage}"
  
  # Симлинк для запуска из терминала
  install -dm755 "${pkgdir}/usr/bin"
  ln -s "/opt/${pkgname}/${_appimage}" "${pkgdir}/usr/bin/disc-image-studio-rust"

  # Поиск и установка .desktop файла
  local _desktop
  _desktop=$(find squashfs-root -maxdepth 3 -name "*.desktop" | head -n 1)
  if [ -n "$_desktop" ]; then
    install -Dm644 "$_desktop" "${pkgdir}/usr/share/applications/io.github.imexoqq.DiscImageStudio.desktop"
    sed -i 's|Exec=.*|Exec=/usr/bin/disc-image-studio-rust|' "${pkgdir}/usr/share/applications/io.github.imexoqq.DiscImageStudio.desktop"
  fi
  
  # Установка иконки
  if [ -f "squashfs-root/.DirIcon" ]; then
    install -Dm644 "squashfs-root/.DirIcon" "${pkgdir}/usr/share/pixmaps/disc-image-studio-rust.png"
  fi
  
  # Поиск и установка лицензии (если есть внутри образа)
  local _license
  _license=$(find squashfs-root -maxdepth 3 -iname "LICENSE*" | head -n 1)
  if [ -n "$_license" ]; then
    install -Dm644 "$_license" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  fi
}


