# Maintainer: Mohammadreza Khani
# This PKGBUILD is updated by CI on tagged releases (see packaging/arch/publish-aur.sh).
# Hand-edits are fine but will be overwritten on the next tagged release.

pkgname=dicto
pkgver=0.7.1
pkgrel=1
pkgdesc="Minimal native dictionary app for MDX/MDD files"
arch=('x86_64')
url="https://github.com/logi-camp/dicto"
license=('AGPL-3.0-or-later')
depends=(
  'gtk3'
  'alsa-lib'
  'libxkbcommon'
  'xdotool'
  'hicolor-icon-theme'
)
makedepends=(
  'cargo'
  'git'
  'rust'
  'clang'
  'pkgconf'
)
optdepends=(
  'vulkan-driver: GPU rendering'
  'vulkan-intel: Intel GPU support'
)
options=(!lto)

source=("$pkgname-$pkgver.tar.gz::https://github.com/logi-camp/dicto/archive/refs/tags/v${pkgver}.tar.gz")
# Checksum is injected by CI from the real tag tarball (not SKIP).
b2sums=('792e7b15038d69b18ede81cd9850d44e0a56b47d7fc202b9b8651c56e37e20e6a6213c7bc05647e537b90bbc306be20de3ad952b199125d823a80cb1e5bc8ef1')

build() {
  cd "$srcdir/dicto-${pkgver}"

  export CARGO_TARGET_DIR="$srcdir/dicto-${pkgver}/target"
  cargo build --release --package dicto
}

package() {
  cd "$srcdir/dicto-${pkgver}"

  install -Dm755 "$srcdir/dicto-${pkgver}/target/release/dicto" \
    "$pkgdir/usr/bin/dicto"

  install -Dm644 "$srcdir/dicto-${pkgver}/packaging/arch/dicto.desktop" \
    "$pkgdir/usr/share/applications/dicto.desktop"

  # Reverse-DNS app id for the XDG GlobalShortcuts portal; NoDisplay, so it
  # does not duplicate the launcher entry above.
  install -Dm644 "$srcdir/dicto-${pkgver}/packaging/arch/com.mohamad.dicto.desktop" \
    "$pkgdir/usr/share/applications/com.mohamad.dicto.desktop"

  install -Dm644 assets/icon.svg \
    "$pkgdir/usr/share/icons/hicolor/scalable/apps/dicto.svg"

  install -Dm644 LICENSE \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
