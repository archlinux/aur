# Maintainer: smiley <smiley@aur.archlinux.org>
pkgname=cosmic-ext-tweaks
pkgver=0.2.5
pkgrel=1
pkgdesc="A tweaking tool for the COSMIC desktop."
arch=('x86_64')
url="https://github.com/cosmic-ext-orbit/cosmic-ext-tweaks"
license=('GPL-3.0-or-later')
depends=(
  'hicolor-icon-theme'
  'libxkbcommon'
)
makedepends=(
  'cargo'
  'git'
  'just'
  'mold'
)
conflicts=('cosmic-ext-tweaks-git')
source=("$pkgname-$pkgver.tar.gz::https://github.com/cosmic-ext-orbit/cosmic-ext-tweaks/archive/refs/tags/$pkgver.tar.gz")
sha256sums=('bb8f7fa84315149f84e38ddf6d969c8d397c3ce3cbf5e04c918e5ee949505da6')

prepare() {
  cd cosmic-ext-tweaks-$pkgver
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd cosmic-ext-tweaks-$pkgver
  export RUSTUP_TOOLCHAIN=stable
  RUSTFLAGS+=" -C link-arg=-fuse-ld=mold"
  just build-release --frozen
}

package() {
  cd cosmic-ext-tweaks-$pkgver
  just rootdir="$pkgdir" install
}
