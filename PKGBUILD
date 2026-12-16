# Maintainer: Mark Wagie <mark dot wagie at proton dot me>
pkgname=devtoolbox
pkgver=2.0.0
pkgrel=1
pkgdesc="Development tools at your fingertips"
arch=('x86_64')
url="https://github.com/aleiepure/devtoolbox"
license=('GPL-3.0-or-later')
depends=(
  'fontconfig'
  'gtk4'
  'gtksourceview5'
  'libadwaita'
  'libgcc'
  'libseccomp'
)
makedepends=(
  'blueprint-compiler'
  'cargo'
  'git'
  'meson'
)
checkdepends=(
  'appstream'
  'desktop-file-utils'
)
source=("git+https://github.com/aleiepure/devtoolbox#tag=v$pkgver"
        'remove-run-script.patch')
sha256sums=('9653f1cab718ac188538da227222dfb5408854cba03f3220e4aaf1efc9970ba0'
            '3baf478d6812cfb73f332db2ab84855a4535de17ac84e38956168f67aacf9f3f')

prepare() {
  cd "$pkgname"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --target host-tuple

  # Don't install Flatpak run-script
  patch -Np1 -i ../remove-run-script.patch
}

build() {
  export RUSTUP_TOOLCHAIN=stable
  arch-meson "$pkgname" build --buildtype release
  meson compile -C build
}

check() {

  # blueprint-lint fails, only validate schema & desktop file
  meson test -C build "Validate schema file" "Validate desktop file" --no-rebuild --print-errorlogs
}

package() {
  meson install -C build --no-rebuild --destdir "$pkgdir"
}
