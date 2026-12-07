pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r3842.g6b369b5
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r3842.g6b369b5-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r3842.g6b369b5/opencode-rune-git-0.0.0.dev.r3842.g6b369b5-1-x86_64.pkg.tar.zst")
sha256sums=('822e4cfae3c2b52cfe9c94073985907661f87ecf9d0a4688a784052fe3c955b1')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r3842.g6b369b5-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
