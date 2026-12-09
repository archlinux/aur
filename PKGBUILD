pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4139.gf082b60
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4140.g4e06172-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4139.gf082b60/opencode-rune-git-0.0.0.dev.r4140.g4e06172-1-x86_64.pkg.tar.zst")
sha256sums=('db9bbf20efbf9e21abab56a872894dfcabc35e071734ff1d6f3c2104925af176')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4140.g4e06172-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
