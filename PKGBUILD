# Maintainer: rellit <https://github.com/rellit>
#
# Source of the AUR package strax-bin: the Linux tarball of a GitHub
# release. .github/workflows/publish.yml publishes it after each release
# with packaging/aur/publish.sh, which fills in pkgver, pkgrel and the
# checksums. Change the package here, not on the AUR.

pkgname=strax-bin
_name=strax
pkgver=0.1.0
pkgrel=1
pkgdesc='Lean text editor that starts in under 150 ms (prebuilt)'
arch=('x86_64' 'aarch64')
url='https://github.com/rellit/strax'
# Strax is MIT; the bundled font JetBrains Mono is OFL-1.1. The licences of
# the compiled-in crates are in THIRD-PARTY-LICENSES.html.
license=('MIT' 'OFL-1.1')
# The program links only glibc and libgcc; it loads the X11 or Wayland
# libraries at run time.
depends=(
  'gcc-libs'
  'glibc'
  'hicolor-icon-theme'
  'libxcursor'
  'libxi'
  'libxkbcommon'
  'libxkbcommon-x11'
  'libxrandr'
  'wayland'
)
optdepends=(
  'vulkan-icd-loader: GPU renderer (--renderer gpu)'
  'xdg-desktop-portal: open and save dialogs'
)
provides=("$_name")
conflicts=("$_name")
options=('!debug' '!strip')
source_x86_64=("$url/releases/download/v$pkgver/$_name-$pkgver-linux-x86_64.tar.xz")
source_aarch64=("$url/releases/download/v$pkgver/$_name-$pkgver-linux-aarch64.tar.xz")
sha256sums_x86_64=('fd224262c5b18a6e3e2d1874c3ba3afce5ded75d35da0bdf79386ee5c5d58e7a')
sha256sums_aarch64=('7a5fa9cfd3edec6e72d05d8f10ee415769431ca99b431b8709be564a03dbc2e0')

package() {
  cd "$_name-$pkgver-linux-$CARCH"
  # bin/strax finds its grammars in ../share/strax/grammars.
  install -Dm755 "bin/$_name" "$pkgdir/usr/bin/$_name"
  cp -r share "$pkgdir/usr/"
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE THIRD-PARTY-LICENSES.html
}
