# Maintainer: BlucherSKK <rus.bondarenko2007@gmail.com>

pkgname=gefach-bin
pkgver=1.0.28
pkgrel=1
_tag=1.0.28
pkgdesc='Lightweight pure-Rust Wayland stacking compositor (custom DRM/GBM/EGL/GLES2 stack, zero libxkbcommon) (prebuilt binary)'
arch=('x86_64')
url='https://github.com/BlucherSKK/Gefach'
license=('GPL-3.0-only')
depends=('glibc' 'libglvnd' 'libinput' 'mesa' 'seatd' 'systemd-libs')
optdepends=(
  'python: for gefach-config-wizard and gefach-update-wizard'
  'wlr-randr: live monitor probing and applying in gefach-config-wizard'
  'ttf-font: antialiased system font for window titles, menus, and OSD (falls back to built-in bitmap font)'
  'waybar: status bar with keyboard layout widget'
  'socat: stream $GEFACH_LAYOUT_SOCKET to waybar'
  'xdg-desktop-portal-wlr: screen sharing and desktop portals'
  'xorg-xwayland: X11 application support'
  'gefach-dockapp-gfclock: Window Maker-style clock dockapp module'
  'gefach-dockapp-gfsystemtray: Window Maker-style system tray dockapp module'
  'gefach-dockapp-gfinfo: Window Maker-style network info dockapp module'
  'gefach-dockapp-gfeyes: Window Maker-style cursor-tracking eyes dockapp module'
  'gefach-dockapp-gfscreensaver: Window Maker-style mini screensaver dockapp module'
  'gefach-dockapp-gfmix: Window Maker-style audio mixer dockapp module'
  'gefach-dockapp-gflayout: Window Maker-style keyboard layout dockapp module'
)
provides=('gefach=1.0.28')
conflicts=('gefach')
options=('!strip')
backup=('etc/xdg/gefach/rc.xml' 'etc/xdg/gefach/menu.xml' 'etc/xdg/gefach/themerc-override')
source=("gefach-${_tag}-linux-x86_64.tar.gz::https://github.com/BlucherSKK/Gefach/releases/download/${_tag}/gefach-${_tag}-linux-x86_64.tar.gz")
sha256sums=('8c195d1775261fc6ab8c4125368769c090265724b10e89cd8bfd96831833e492')

package() {
  cd "gefach-${_tag}-linux-x86_64"
  install -Dm755 "bin/gefach" "${pkgdir}/usr/bin/gefach"
  install -Dm755 "bin/gefnag" "${pkgdir}/usr/bin/gefnag"
  install -Dm755 "bin/gefach-sensible-terminal" "${pkgdir}/usr/bin/gefach-sensible-terminal"
  install -Dm755 "bin/gefach-config-wizard" "${pkgdir}/usr/bin/gefach-config-wizard"
  install -Dm755 "bin/gefach-update-wizard" "${pkgdir}/usr/bin/gefach-update-wizard"

  install -Dm644 "etc/xdg/gefach/rc.xml" "${pkgdir}/etc/xdg/gefach/rc.xml"
  install -Dm644 "etc/xdg/gefach/menu.xml" "${pkgdir}/etc/xdg/gefach/menu.xml"
  install -Dm644 "etc/xdg/gefach/themerc-override" "${pkgdir}/etc/xdg/gefach/themerc-override"

  install -Dm644 "share/wayland-sessions/gefach.desktop" "${pkgdir}/usr/share/wayland-sessions/gefach.desktop"
  install -Dm644 "share/xdg-desktop-portal/gefach-portals.conf" "${pkgdir}/usr/share/xdg-desktop-portal/gefach-portals.conf"
  install -Dm644 "lib/systemd/user/gefach-session.target" "${pkgdir}/usr/lib/systemd/user/gefach-session.target"
  install -Dm644 "share/icons/hicolor/scalable/apps/gefach.svg" "${pkgdir}/usr/share/icons/hicolor/scalable/apps/gefach.svg"
  install -Dm644 "share/icons/hicolor/scalable/apps/gefach-symbolic.svg" "${pkgdir}/usr/share/icons/hicolor/scalable/apps/gefach-symbolic.svg"
  install -Dm644 "share/pixmaps/gefach-logo.png" "${pkgdir}/usr/share/pixmaps/gefach-logo.png"

  install -Dm644 "docs/rc.xml" "${pkgdir}/usr/share/doc/gefach/examples/rc.xml"
  install -Dm644 "docs/menu.xml" "${pkgdir}/usr/share/doc/gefach/examples/menu.xml"
  install -Dm644 "docs/themerc" "${pkgdir}/usr/share/doc/gefach/examples/themerc"

  install -Dm644 "README.md" "${pkgdir}/usr/share/doc/gefach/README.md"
  install -Dm644 "README.ru.md" "${pkgdir}/usr/share/doc/gefach/README.ru.md"
  install -Dm644 "README.de.md" "${pkgdir}/usr/share/doc/gefach/README.de.md"
  install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
