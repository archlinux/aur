pkgname=opencode-git-bin
pkgver=2.5.1.r5761.gd57ce58
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5761.gd57ce58-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5761.gd57ce58/opencode-git-2.5.1.r5761.gd57ce58-1-x86_64.pkg.tar.zst")
sha256sums=('fd4732d7bdc433523bc522a5dd5299beaa1473e3ccce951b9d8e7d862082945b')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5761.gd57ce58-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
