# Maintainer: "Federico Paolini"<nightranger7@gmail.com>

pkgname=playontv-git
pkgver=r0.7.0.r31.3c445f0
pkgrel=1
pkgdesc="10-foot TV launcher built in Lazarus/FPC (Qt6) with remote, built-in gamepad mouse, and PWA support"
arch=('x86_64' 'aarch64')
url="https://github.com/nightranger73/PlayOnTV"
license=('MIT')
depends=('qt6pas' 'qt6-base' 'libx11')
makedepends=('git' 'lazarus' 'fpc' 'qt6pas')
optdepends=(
  'curl: HTTPS PWA icon fetching (falls back to wget if absent)'
  'librsvg: SVG icon rendering for Linux .desktop entries'
  'libcec: TV remote control via HDMI-CEC (cec-client)'
  'libxtst: built-in gamepad mouse & keyboard emulation on X11'
  'xdotool: Virtual Keyboard text injection into browsers on X11'
  'wtype: Virtual Keyboard text injection into browsers on Wayland (Sway/Hyprland)'
  'ydotool: Virtual Keyboard text injection on Wayland GNOME/KDE'
)
provides=('playontv')
conflicts=('playontv')
source=("${pkgname}::git+https://github.com/nightranger73/PlayOnTV.git")
sha256sums=('SKIP')

pkgver() {
  cd "${srcdir}/${pkgname}"
  printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

build() {
  cd "${srcdir}/${pkgname}"
  lazbuild --widgetset=qt6 --build-mode=Release PlayOnTV.lpi
}

package() {
  cd "${srcdir}/${pkgname}"

  install -Dm755 bin/PlayOnTV "${pkgdir}/usr/bin/playontv"

  if [ -d assets ]; then
    install -dm755 "${pkgdir}/usr/share/playontv/assets"
    cp -a assets/* "${pkgdir}/usr/share/playontv/assets/"
  fi

  if [ -d locales ]; then
    install -dm755 "${pkgdir}/usr/share/playontv/locales"
    cp -a locales/* "${pkgdir}/usr/share/playontv/locales/"
  fi

  install -Dm644 packaging/linux/playontv.desktop \
    "${pkgdir}/usr/share/applications/playontv.desktop"

  if [ -f packaging/linux/playontv-autostart.desktop ]; then
    install -Dm644 packaging/linux/playontv-autostart.desktop \
      "${pkgdir}/etc/xdg/autostart/playontv.desktop"
  fi

  if [ -f launcher_config.json ]; then
    install -Dm644 launcher_config.json \
      "${pkgdir}/usr/share/playontv/launcher_config.json"
  fi

  if [ -f GAMEPAD_MOUSE_CHEATSHEET.md ]; then
    install -Dm644 GAMEPAD_MOUSE_CHEATSHEET.md \
      "${pkgdir}/usr/share/playontv/GAMEPAD_MOUSE_CHEATSHEET.md"
  fi

  if [ -f packaging/linux/icon.png ]; then
    install -Dm644 packaging/linux/icon.png \
      "${pkgdir}/usr/share/icons/hicolor/256x256/apps/playontv.png"
  elif [ -f assets/app_icon.png ]; then
    install -Dm644 assets/app_icon.png \
      "${pkgdir}/usr/share/icons/hicolor/256x256/apps/playontv.png"
  fi

  if [ -f packaging/linux/icon.svg ]; then
    install -Dm644 packaging/linux/icon.svg \
      "${pkgdir}/usr/share/icons/hicolor/scalable/apps/playontv.svg"
  elif [ -f assets/app_icon.svg ]; then
    install -Dm644 assets/app_icon.svg \
      "${pkgdir}/usr/share/icons/hicolor/scalable/apps/playontv.svg"
  fi
}
