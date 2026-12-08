# Maintainer: CPT-Dawn <ping@cptdawn.dev>
#
# The zenith-bar-git AUR package: the latest main, built from a git checkout.
# Same depends, optdepends, options, install file, check() and package() as
# packaging/aur/PKGBUILD; keep them in step. pkgver() derives the version from
# the last tag, so the aur-git workflow only re-publishes when this file changes.
pkgname=zenith-bar-git
_pkgname=zenith-bar
pkgver=2.6.0.r7.g8b8e42f
pkgrel=1
pkgdesc="The lightest beautiful status bar for Wayland: GTK4 glass themes at zero idle CPU, for Hyprland, Sway, niri and river (git version)"
arch=('x86_64')
url="https://github.com/CPT-Dawn/Zenith"
license=('MIT')
depends=(
  'libgcc'
  'glib2'
  'glibc'
  'graphene'
  'gtk4>=1:4.22'
  'gtk4-layer-shell'
  'libsoup3'
  'pango'
)
makedepends=('cargo' 'git')
optdepends=('ttf-inter: the recommended UI font'
            'hoarder: clipboard history for the clipboard module')
provides=('zenith-bar')
conflicts=('zenith-bar' 'zenith-bar-bin')
options=('!lto')
install="${_pkgname}.install"
source=("${_pkgname}::git+${url}.git")
sha256sums=('SKIP')

pkgver() {
  cd "${srcdir}/${_pkgname}"
  git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
  cd "${srcdir}/${_pkgname}"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
  cd "${srcdir}/${_pkgname}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release
}

check() {
  cd "${srcdir}/${_pkgname}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo test --frozen --release
}

package() {
  cd "${srcdir}/${_pkgname}"
  install -Dm755 target/release/zenith-bar "${pkgdir}/usr/bin/zenith-bar"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${_pkgname}/LICENSE"
  install -Dm644 README.md "${pkgdir}/usr/share/doc/${_pkgname}/README.md"
}
