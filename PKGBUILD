pkgname=opencode-git-bin
pkgver=2.6.7.r707.gdfe6130
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r707.gdfe6130-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r707.gdfe6130/opencode-git-2.6.7.r707.gdfe6130-1-x86_64.pkg.tar.zst")
sha256sums=('2c2a466dbbdb2a088fb2dcea194598802b890e32e5d0cac630dfbac7298eab2f')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r707.gdfe6130-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
