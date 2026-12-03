# Maintainer: Thiago Lucio <thiago.dev.lucio@gmail.com>

pkgname=jff-settings-git
pkgbase=jff-settings-git
_pkgname=jff-settings
pkgver=0.1.0.r8.g5859714
pkgrel=1
pkgdesc='GTK4 / libadwaita settings app for the jff Wayland compositor'
arch=('x86_64' 'aarch64')
url='https://github.com/JFF-WM/jff-settings'
license=('GPL-3.0-or-later')
depends=(
  'gcc-libs'
  'glibc'
  'glib2'
  'gtk4'
  'libadwaita'
  'xkeyboard-config'
)
makedepends=(
  'cargo'
  'git'
  'pkgconf'
)
optdepends=(
  'jff: validates every save with `jff check-config` and talks to the running compositor'
  'wlr-randr: list the display modes of each monitor'
)
provides=("$_pkgname")
conflicts=("$_pkgname")
options=('!lto')
source=("$_pkgname::git+${url}.git")
sha256sums=('SKIP')

pkgver() {
  cd "$_pkgname"
  printf '0.1.0.r%s.g%s' \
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
  cargo build --frozen --release -p "$_pkgname"
}

check() {
  cd "$_pkgname"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo test --frozen --release -p "$_pkgname-core"
}

package() {
  cd "$_pkgname"

  install -Dm755 "target/release/$_pkgname" "$pkgdir/usr/bin/$_pkgname"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$_pkgname/README.md"

  install -Dm644 /dev/stdin "$pkgdir/usr/share/applications/dev.jff.Settings.desktop" <<EOF
[Desktop Entry]
Type=Application
Name=jff Settings
Comment=Edit the jff compositor configuration
Exec=jff-settings
Icon=preferences-system
Terminal=false
Categories=Settings;DesktopSettings;GTK;
Keywords=jff;compositor;wayland;config;
EOF
}
