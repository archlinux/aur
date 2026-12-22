# Maintainer: Felitendo
# Contributor: Infrawrench LLC <astrid@infrawrench.com>
# This PKGBUILD is updated automatically:
# https://github.com/Felitendo/PKGBUILDS

pkgname=schist
pkgver=1.0.0
pkgrel=1
pkgdesc="Layered image editor with PSD and Affinity support"
arch=('x86_64' 'aarch64')
url="https://github.com/Infrawrench/schist"
license=('MIT')
# Upstream's own list (packaging/linux/aur/schist), checked by pkg.sh on every
# new version. fontconfig, wayland and the Vulkan loader are dlopen'd.
# vulkan-driver: the loader alone draws nothing.
depends=('fontconfig' 'freetype2' 'hicolor-icon-theme' 'libgphoto2' 'libxcb'
         'libxkbcommon' 'libxkbcommon-x11' 'vulkan-driver' 'vulkan-icd-loader'
         'wayland')
# dlopen'd, the app starts without it
optdepends=('libheif>=1.23.4: HEIC import')
# clang + mold: upstream's .cargo/config.toml links with them on x86_64
makedepends=('cargo' 'clang' 'libgphoto2' 'mold')
# !lto: makepkg's -flto=auto turns ring's C objects into GCC bitcode that the
# clang link cannot read
options=('!lto')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/v${pkgver}.tar.gz")
sha256sums=('f026e89e0b98fe4c8f0d7321ac4ca2767bf2df9da95c72e9bc85965cb6601ee4')

prepare() {
  cd "$pkgname-$pkgver"

  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/^host: //p')"
}

build() {
  cd "$pkgname-$pkgver"

  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release -p schist-app
}

package() {
  cd "$pkgname-$pkgver"

  install -Dm755 target/release/schist "$pkgdir/usr/bin/schist"
  install -Dm644 packaging/linux/schist.desktop \
    "$pkgdir/usr/share/applications/schist.desktop"
  # named after the desktop entry's Icon= key
  install -Dm644 packaging/linux/schist.png \
    "$pkgdir/usr/share/icons/hicolor/256x256/apps/com.infrawrench.schist.png"
  install -Dm644 packaging/linux/com.infrawrench.schist.mime.xml \
    "$pkgdir/usr/share/mime/packages/com.infrawrench.schist.xml"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
