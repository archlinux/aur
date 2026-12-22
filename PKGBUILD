# Maintainer: rellit <https://github.com/rellit>
#
# Source of the AUR package strax-bin: the Linux tarball of a GitHub
# release. .github/workflows/publish.yml publishes it after each release
# with packaging/aur/publish.sh, which fills in pkgver, pkgrel and the
# checksums. Change the package here, not on the AUR.

pkgname=strax-bin
_name=strax
pkgver=0.4.0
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
sha256sums_x86_64=('3999e89af3ca9f1c08bbb4d7e791208f46f5c5dbcfbb16ecfdeb9861a8d0d4e0')
sha256sums_aarch64=('c0033b861ba1ba9f03611872f93ad6ee0d311b507b61f9292f11d3f7a623efbc')

package() {
  cd "$_name-$pkgver-linux-$CARCH"
  # bin/strax finds its grammars and extensions in ../share/strax.
  install -Dm755 "bin/$_name" "$pkgdir/usr/bin/$_name"
  cp -r share "$pkgdir/usr/"
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE THIRD-PARTY-LICENSES.html
}
