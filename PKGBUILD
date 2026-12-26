pkgname=opencode-git-bin
pkgver=2.6.7.r410.gd348fa4
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r410.gd348fa4-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r410.gd348fa4/opencode-git-2.6.7.r410.gd348fa4-1-x86_64.pkg.tar.zst")
sha256sums=('0be9d0158d7c89f64376590d944a08059ee1eefbbc9a4957167e1c29606cfe4e')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r410.gd348fa4-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
