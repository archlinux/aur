pkgname=opencode-git-bin
pkgver=2.5.1.r5610.g81ca0db
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5610.g81ca0db-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5610.g81ca0db/opencode-git-2.5.1.r5610.g81ca0db-1-x86_64.pkg.tar.zst")
sha256sums=('1629becbc2f360b1e916fbd32bfdeebcb955b1089000b87d3d250bb677050e69')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5610.g81ca0db-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
