# Maintainer: Thiago Lucio <thiago.dev.lucio@gmail.com>

pkgname=jff-git
pkgbase=jff-wm
_pkgname=jff
pkgver=0.0.1
pkgrel=1
pkgdesc='A hybrid floating-and-tiling Wayland compositor built for daily desktop ergonomics and low-latency gaming'
arch=('x86_64' 'aarch64')
url='https://github.com/JFF-WM/jff'
license=('GPL-3.0-or-later')
depends=(
  'gcc-libs'
  'glibc'
  'libinput'
  'libxkbcommon'
  'mesa'
  'seatd'
  'systemd-libs'
  'wayland'
)
makedepends=(
  'cargo'
  'git'
  'pkgconf'
)
optdepends=(
  'xwayland-satellite: run X11 applications'
  'xdg-desktop-portal-gtk: file chooser, app chooser, settings portals'
  'xdg-desktop-portal-wlr: screenshot and screencast portal'
  'noto-fonts-emoji: emoji rendering'
  'ttf-dejavu: default OSD font'
  'libnotify: screenshot notifications (notify-send)'
  'ddcutil: external monitor brightness'
  'alacritty: default terminal'
)
provides=("$_pkgname")
conflicts=("$_pkgname")
options=('!lto')
_url="git+${url}.git"
source=("$_pkgname::$_url")
sha256sums=('SKIP')

pkgver() {
  cd "$_pkgname"
  printf '0.0.1.r%s.g%s' \
    "$(git rev-list --count HEAD)" \
    "$(git rev-parse --short HEAD)"
}

prepare() {
  cd "$_pkgname"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$_pkgname"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target

  export JFF_REV="$(git rev-parse --short HEAD)"
  export JFF_BUILT="$(date -u -d "@${SOURCE_DATE_EPOCH:-$(date +%s)}" '+%Y-%m-%d %H:%M:%S %z')"

  cargo build --frozen --release
}

#check() {
#  cd "$_pkgname"
#  export RUSTUP_TOOLCHAIN=stable
#  export CARGO_TARGET_DIR=target
#  export JFF_REV=test JFF_BUILT=test
#  cargo test --frozen
#}

package() {
  cd "$_pkgname"

  install -Dm755 "target/release/$_pkgname" "$pkgdir/usr/bin/$_pkgname"
  install -Dm644 config.example "$pkgdir/usr/share/doc/$_pkgname/config.example"

  install -dm755 "$pkgdir/usr/share/wayland-sessions"
  cat >"$pkgdir/usr/share/wayland-sessions/$_pkgname.desktop" <<EOF
[Desktop Entry]
Name=jff
Comment=A minimal stacking Wayland compositor
Exec=jff
Type=Application
DesktopNames=jff
EOF
}
