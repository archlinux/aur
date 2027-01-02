# Maintainer: Daniel Albers <daniel@lbe.rs>

pkgname=wayriety-git
pkgver=0.1.0.r0.gc12d5df
pkgrel=1
pkgdesc='Wayland-first headless wallpaper daemon, CLI, and system tray'
arch=('x86_64' 'aarch64')
url='https://github.com/AlD/Wayriety'
license=('GPL-3.0-only')
provides=('wayriety')
conflicts=('wayriety')
install=wayriety.install
options=('!lto')
depends=(
  'gcc-libs'
  'glibc'
  'sqlite'
  'libwebp'
  'dav1d'
)
makedepends=(
  'cargo'
  'git'
  'pkgconf'
)
optdepends=(
  'noctalia: Native Noctalia 5.8+ wallpaper & lock screen backend (companion plugin: ald/wayriety)'
  'awww: wlroots wallpaper backend'
  'hyprpaper: Hyprland wallpaper backend'
  'wpaperd: Wayland wallpaper daemon backend'
  'swaybg: Sway/wlroots static wallpaper backend'
  'wl-clipboard: Clipboard URL monitoring via wl-paste'
  'xdg-utils: Open current wallpaper from wayriety-tray via xdg-open'
  'waybar: Custom status bar module (contrib/waybar) and SNI tray host'
  'fuzzel: Wayland dmenu wallpaper picker (contrib/launcher/wayriety-menu.sh)'
  'rofi: Alternative dmenu wallpaper picker (contrib/launcher/wayriety-menu.sh)'
  'python: Helper scripts in contrib/waybar and contrib/launcher'
)
source=("wayriety::git+https://github.com/AlD/Wayriety.git")
b2sums=('SKIP')

pkgver() {
  cd wayriety
  git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
  cd wayriety
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd wayriety
  export CARGO_TARGET_DIR=target
  cargo build --release --frozen
}

check() {
  cd wayriety
  export CARGO_TARGET_DIR=target
  cargo test --frozen
}

package() {
  cd wayriety
  export CARGO_TARGET_DIR=target
  install -Dm755 target/release/wayriety "${pkgdir}/usr/bin/wayriety"
  ln -s wayriety "${pkgdir}/usr/bin/wayrietyd"
  ln -s wayriety "${pkgdir}/usr/bin/wayriety-tray"

  install -Dm644 systemd/wayrietyd.service \
    "${pkgdir}/usr/lib/systemd/user/wayrietyd.service"
  install -Dm644 systemd/wayrietyd.socket \
    "${pkgdir}/usr/lib/systemd/user/wayrietyd.socket"
  install -Dm644 systemd/wayriety-tray.service \
    "${pkgdir}/usr/lib/systemd/user/wayriety-tray.service"

  install -Dm644 LICENSE \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 config.example.toml \
    "${pkgdir}/usr/share/wayriety/config.example.toml"

  if [[ -d contrib ]]; then
    install -dm755 "${pkgdir}/usr/share/wayriety/contrib"
    cp -a contrib/. "${pkgdir}/usr/share/wayriety/contrib/"
    find "${pkgdir}/usr/share/wayriety/contrib" -name '__pycache__' -exec rm -rf {} +
  fi
}
