# Maintainer: BlucherSKK <rus.bondarenko2007@gmail.com>

pkgname=gefach
pkgver=0.1.10
pkgrel=1
_tag=0.1.10
pkgdesc='Lightweight pure-Rust Wayland stacking compositor (custom DRM/GBM/EGL/GLES2 stack, zero libxkbcommon)'
arch=('x86_64')
url='https://github.com/BlucherSKK/Gefach'
license=('GPL-3.0-only')
depends=('foot' 'glibc' 'gcc-libs' 'libdrm' 'libinput' 'mesa' 'python' 'seatd' 'systemd-libs' 'ttf-dejavu' 'wayland' 'wlr-randr')
makedepends=('cargo' 'clang' 'pkgconf' 'rust')
optdepends=(
  'waybar: status bar with keyboard layout widget'
  'socat: stream $GEFACH_LAYOUT_SOCKET to waybar'
  'xdg-desktop-portal-wlr: screen sharing and desktop portals'
)
options=('!lto')
backup=('etc/xdg/gefach/rc.xml' 'etc/xdg/gefach/menu.xml' 'etc/xdg/gefach/themerc-override')
source=("${pkgname}-${_tag}.tar.gz::https://github.com/BlucherSKK/Gefach/archive/refs/tags/${_tag}.tar.gz")
sha256sums=('4e58d2f7f14a9775467a75e061ab8661ae08199331525e8e4a372b1804ba4f71')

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
