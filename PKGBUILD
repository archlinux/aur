pkgname=opencode-git-bin
pkgver=2.6.7.r463.gfeb5081
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r463.gfeb5081-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r463.gfeb5081/opencode-git-2.6.7.r463.gfeb5081-1-x86_64.pkg.tar.zst")
sha256sums=('2881738d5d004cd1d18e9f5ff9f56fcb7341566cee77ec73f3736475bf5997df')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r463.gfeb5081-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
