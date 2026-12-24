# Maintainer: Felitendo
# This PKGBUILD is updated automatically:
# https://github.com/Felitendo/PKGBUILDS

pkgname=waypointer
pkgver=0.2.0
pkgrel=1
pkgdesc="A tiny hand on a stick that points at things on your screen"
arch=('x86_64' 'aarch64')
url="https://github.com/Felitendo/waypointer"
license=('MIT')
# fontconfig, wayland and the Vulkan loader are dlopen'd.
# vulkan-driver: the loader alone draws nothing.
depends=('alsa-lib' 'fontconfig' 'gcc-libs' 'glibc' 'hicolor-icon-theme' 'libxkbcommon'
         'vulkan-driver' 'vulkan-icd-loader' 'wayland')
optdepends=('kwin: shortcuts, Alt and Shift, and panels that stay usable on KDE Plasma'
            'xdg-desktop-portal: picking the picture for your own hand')
makedepends=('cargo')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/v${pkgver}.tar.gz")
sha256sums=('d354420768d3aa984f013b95fe8741366101a4d6c67450854d84dd03a1eaf41d')
# GitHub names the folder after the repo, which is spelled Waypointer
_srcname="Waypointer-${pkgver}"

prepare() {
  cd "$_srcname"

  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/^host: //p')"
}

build() {
  cd "$_srcname"

  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release
}

package() {
  cd "$_srcname"

  # Upstream's Makefile: the binary, the hands and sounds, the icons, the
  # desktop file, the README and the license.
  make DESTDIR="$pkgdir" PREFIX=/usr install
}
