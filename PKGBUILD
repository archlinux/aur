# Maintainer: Neal Peng <vimlinux@proton.me>
# Contributor: carlos.quin

pkgname=quiet-md-bin
pkgver=0.2.19
pkgrel=1
pkgdesc='Quiet: local-first notes editor and command-line client (official binaries)'
arch=('x86_64')
url='https://quiet.md'
license=('MIT')
depends=(
  'glibc'
  'libgcc'
  'fontconfig'
  'hicolor-icon-theme'
  'libx11'
  'libxcb'
  'libxkbcommon'
  'libxkbcommon-x11'
  'vulkan-icd-loader'
  'wayland'
  'xdg-utils'
)
optdepends=(
  'noto-fonts-cjk: CJK font rendering'
  'webkit2gtk-4.1: printing and PDF export'
  'xdg-desktop-portal: native file picker'
)
provides=("quiet-md=$pkgver")
conflicts=('quiet-md')
options=('!strip')

_archive="quiet-md-bin-$pkgver-$pkgrel-x86_64.pkg.tar.zst"

source_x86_64=("$pkgname-$pkgver-$pkgrel-x86_64.pkg.tar.zst::https://github.com/s1dashu/quiet-md/releases/download/v$pkgver/$_archive")
sha256sums_x86_64=('aa278e1d4d218c424052b17e9296e16ab7346793b6e359ba6dbfd489714f28b3')

noextract=("$pkgname-$pkgver-$pkgrel-x86_64.pkg.tar.zst")

package() {
  bsdtar -xf "$srcdir/$pkgname-$pkgver-$pkgrel-x86_64.pkg.tar.zst" -C "$pkgdir" \
    --exclude .PKGINFO \
    --exclude .BUILDINFO \
    --exclude .MTREE
}
