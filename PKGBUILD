# Maintainer: Neal Peng <vimlinux@proton.me>
# Contributor: carlos.quin

pkgname=quiet-md-bin
pkgver=0.2.21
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

_archive="quiet-md-bin-$pkgver-1-x86_64.pkg.tar.zst"

source_x86_64=("$pkgname-$pkgver-1-x86_64.pkg.tar.zst::https://github.com/s1dashu/quiet-md/releases/download/v$pkgver/$_archive")
sha256sums_x86_64=('92ab1573e2ed3b4c0493e949bf7a895abba1ebab79ba1fe2cc6836a4ef738a9f')

noextract=("$pkgname-$pkgver-$pkgrel-x86_64.pkg.tar.zst")

package() {
  bsdtar -xf "$srcdir/$pkgname-$pkgver-$pkgrel-x86_64.pkg.tar.zst" -C "$pkgdir" \
    --exclude .PKGINFO \
    --exclude .BUILDINFO \
    --exclude .MTREE
}
