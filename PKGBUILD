# Maintainer: Leonardo Berbert <leo4berbert@gmail.com>
pkgname=termora
pkgver=1.0.0
# The release as its tag spells it.
_release=1.0.0
pkgrel=1
pkgdesc='Terminal emulator with SSH sessions, SFTP, tunnels and broadcast'
arch=(x86_64 aarch64)
url='https://github.com/leoberbert/termora'
license=(GPL-3.0-only)
depends=(adwaita-icon-theme glibc hicolor-icon-theme libgcc libglvnd libx11 libxcb libxi libxkbcommon libxkbcommon-x11 openssh vulkan-icd-loader wayland)
makedepends=(cargo git just)
optdepends=('gnome-keyring: store SSH passwords and passphrases (any Secret Service provider works)'
            'noto-fonts: default interface and terminal fonts')
# termora-bin (AUR) é outro aplicativo (TermoraDev) e já declara conflito com termora.
conflicts=(termora-bin)
options=(!lto)
source=("$pkgname-$_release.tar.gz::$url/archive/refs/tags/v$_release.tar.gz")
sha256sums=('2b06a9b8460c2e9af81074e7a208aebb93ecd65b932efcd9afa2730db20c3ada')

prepare() {
  cd "$pkgname-$_release"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
  cd "$pkgname-$_release"
  export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
  just build-release --frozen
}

check() {
  cd "$pkgname-$_release"
  export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
  cargo test --frozen --release
}

package() {
  cd "$pkgname-$_release"
  just rootdir="$pkgdir" install
  install -Dm0644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
