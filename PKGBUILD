pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r3901.ge1e5239
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r3901.ge1e5239-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r3901.ge1e5239/opencode-rune-git-0.0.0.dev.r3901.ge1e5239-1-x86_64.pkg.tar.zst")
sha256sums=('31e9e1e6d9528363cc69895853cccd0304a7f016b41d840a527a24c9d5a63db1')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r3901.ge1e5239-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
