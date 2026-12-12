pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4835.gcda3d71
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4836.g6eceb0b-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4835.gcda3d71/opencode-rune-git-0.0.0.dev.r4836.g6eceb0b-1-x86_64.pkg.tar.zst")
sha256sums=('d93f0b00ca3fee85acf717c6668504cf3bbe17e79aaf5a30c02da6180410c6c6')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4836.g6eceb0b-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
