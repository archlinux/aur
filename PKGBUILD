# Maintainer: Joe Pizzimenti <joe.pizzimenti2@gmail.com>

_pkgname=eglantine
pkgname=eglantine-daily-pgo-bin
pkgver=20261201
pkgrel=1
pkgdesc="The Eglantine Nintendo Switch 2 emulator AppImage (PGO build)."
arch=('x86_64')
url="https://github.com/Djihads80/Eglantine"
license=('GPL-3.0-or-later')
depends=('fuse2' 'hicolor-icon-theme')
conflicts=('eglantine' 'eglantine-bin' 'eglantine-pgo-bin' 'eglantine-git')
provides=('eglantine')
options=('!strip' '!debug')

_appimage="${pkgname}-${pkgver}.AppImage"
source_x86_64=(
  "${_appimage}::${url}/releases/download/daily-${pkgver}/eglantine-linux-x86_64-pgo.AppImage"
)
sha256sums_x86_64=('SKIP')

prepare() {
  chmod +x "${_appimage}"
  rm -rf squashfs-root
  ./"${_appimage}" --appimage-extract
}

package() {
  install -Dm755 "${_appimage}" "${pkgdir}/opt/${pkgname}/${pkgname}.AppImage"

  local _desktop _icon _ext
  _desktop=$(find squashfs-root -maxdepth 1 -name "*.desktop" -print -quit)
  if [[ -n "$_desktop" ]]; then
    sed -i \
      -e "s|^Exec=.*|Exec=/usr/bin/eglantine|" \
      -e "s|^Icon=.*|Icon=eglantine|" \
      -e "s|^TryExec=.*|TryExec=eglantine|" \
      "$_desktop"
    install -Dm644 "$_desktop" "${pkgdir}/usr/share/applications/eglantine.desktop"
  fi

  _icon=$(find squashfs-root -maxdepth 1 \( -name "*.svg" -o -name "*.png" \) -print -quit)
  if [[ -n "$_icon" ]]; then
    _ext="${_icon##*.}"
    if [[ "$_ext" == "svg" ]]; then
      install -Dm644 "$_icon" "${pkgdir}/usr/share/icons/hicolor/scalable/apps/eglantine.svg"
    else
      install -Dm644 "$_icon" "${pkgdir}/usr/share/icons/hicolor/256x256/apps/eglantine.png"
    fi
  fi

  install -dm755 "${pkgdir}/usr/bin"
  ln -s "/opt/${pkgname}/${pkgname}.AppImage" "${pkgdir}/usr/bin/eglantine"
}
