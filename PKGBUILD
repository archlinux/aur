pkgname=opencode-git-bin
pkgver=2.7.0.r172.gb9a3da2
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r172.gb9a3da2-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r172.gb9a3da2/opencode-git-2.7.0.r172.gb9a3da2-1-x86_64.pkg.tar.zst")
sha256sums=('51f7d8416a9644e71a973ce9752b8183956d47e8b6ae40318403009e652dd099')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r172.gb9a3da2-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
