# Maintainer: smiley <smiley@aur.archlinux.org>

pkgname=cosmic-ext-applet-logomenu
pkgver=0.9.1
pkgrel=1
pkgdesc='Logo Menu applet for the COSMIC desktop'
arch=('x86_64' 'aarch64')
url='https://github.com/cosmic-utils/cosmic-ext-applet-logomenu'
license=('GPL-3.0-or-later')
depends=('cosmic-applets')
makedepends=('cargo' 'just' 'git')
conflicts=('cosmic-ext-applet-logomenu-git')
provides=('cosmic-ext-applet-logomenu')
source=("https://github.com/cosmic-utils/cosmic-ext-applet-logomenu/archive/v${pkgver}.tar.gz")
sha256sums=('57fae5236cbf7203094f841c5204fded8c5c8712c02f7b9e352a3d678d2adf35')

prepare() {
  cd "${srcdir}/${pkgname}-${pkgver}"
  cargo fetch --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "${srcdir}/${pkgname}-${pkgver}"
  # applet/build.rs derives the workspace target dir from OUT_DIR, which with
  # cargo's current build-script layout puts the generated xdgen files under
  # target/release/xdgen. Set CARGO_TARGET_DIR explicitly so they land in
  # target/xdgen as the justfile's install recipe expects.
  export CARGO_TARGET_DIR="$PWD/target"
  just build-release --frozen
}

package() {
  cd "${srcdir}/${pkgname}-${pkgver}"
  just rootdir="$pkgdir" install
}
