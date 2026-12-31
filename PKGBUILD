# Maintainer: BlucherSKK <rus.bondarenko2007@gmail.com>

pkgname=gefach
pkgver=1.0.16
pkgrel=1
_tag=1.0.16
pkgdesc='Lightweight pure-Rust Wayland stacking compositor (custom DRM/GBM/EGL/GLES2 stack, zero libxkbcommon)'
arch=('x86_64')
url='https://github.com/BlucherSKK/Gefach'
license=('GPL-3.0-only')
depends=('glibc' 'libglvnd' 'libinput' 'mesa' 'seatd' 'systemd-libs')
makedepends=('rust')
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
)
options=('!lto')
backup=('etc/xdg/gefach/rc.xml' 'etc/xdg/gefach/menu.xml' 'etc/xdg/gefach/themerc-override')
source=("${pkgname}-${_tag}.tar.gz::https://github.com/BlucherSKK/Gefach/archive/refs/tags/${_tag}.tar.gz")
sha256sums=('7c1000bd4b9dcc47daaf7e2a71fdb501a00c84668ba91567f109b63669dd7ced')

prepare() {
  cd "Gefach-${_tag#v}"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "Gefach-${_tag#v}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  export GEFACH_VERSION="${pkgver}"
  cargo build --frozen --release --bins
}

check() {
  cd "Gefach-${_tag#v}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo test --frozen
}

package() {
  cd "Gefach-${_tag#v}"
  install -Dm755 "target/release/gefach" "${pkgdir}/usr/bin/gefach"
  install -Dm755 "target/release/gefnag" "${pkgdir}/usr/bin/gefnag"
  install -Dm755 "clients/gefach-sensible-terminal" "${pkgdir}/usr/bin/gefach-sensible-terminal"
  install -Dm755 "clients/gefach-config-wizard" "${pkgdir}/usr/bin/gefach-config-wizard"
  install -Dm755 "clients/gefach-update-wizard" "${pkgdir}/usr/bin/gefach-update-wizard"

  install -Dm644 "docs/rc.xml" "${pkgdir}/etc/xdg/gefach/rc.xml"
  install -Dm644 "docs/menu.xml" "${pkgdir}/etc/xdg/gefach/menu.xml"
  install -Dm644 "docs/themerc" "${pkgdir}/etc/xdg/gefach/themerc-override"

  install -Dm644 "data/gefach.desktop" "${pkgdir}/usr/share/wayland-sessions/gefach.desktop"
  install -Dm644 "data/gefach-portals.conf" "${pkgdir}/usr/share/xdg-desktop-portal/gefach-portals.conf"
  install -Dm644 "data/gefach-session.target" "${pkgdir}/usr/lib/systemd/user/gefach-session.target"
  install -Dm644 "data/gefach.svg" "${pkgdir}/usr/share/icons/hicolor/scalable/apps/gefach.svg"
  install -Dm644 "data/gefach-symbolic.svg" "${pkgdir}/usr/share/icons/hicolor/scalable/apps/gefach-symbolic.svg"
  install -Dm644 "data/gefach-logo.png" "${pkgdir}/usr/share/pixmaps/gefach-logo.png"

  install -Dm644 "docs/rc.xml" "${pkgdir}/usr/share/doc/gefach/examples/rc.xml"
  install -Dm644 "docs/menu.xml" "${pkgdir}/usr/share/doc/gefach/examples/menu.xml"
  install -Dm644 "docs/themerc" "${pkgdir}/usr/share/doc/gefach/examples/themerc"

  install -Dm644 "README.md" "${pkgdir}/usr/share/doc/gefach/README.md"
  install -Dm644 "README.ru.md" "${pkgdir}/usr/share/doc/gefach/README.ru.md"
  install -Dm644 "README.de.md" "${pkgdir}/usr/share/doc/gefach/README.de.md"
  install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
