pkgname=opencode-git-bin
pkgver=2.6.4.r293.g352d0db
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.4.r293.g352d0db-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.4.r293.g352d0db/opencode-git-2.6.4.r293.g352d0db-1-x86_64.pkg.tar.zst")
sha256sums=('7a35bbcf90b131c1dbbb5195f2936b36543ec382aa16de15ffea261da30c5486')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.4.r293.g352d0db-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
