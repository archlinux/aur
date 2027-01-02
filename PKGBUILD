pkgname=opencode-git-bin
pkgver=2.7.0.r366.g3d460e6
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r366.g3d460e6-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r366.g3d460e6/opencode-git-2.7.0.r366.g3d460e6-1-x86_64.pkg.tar.zst")
sha256sums=('b56d248af0ca977b5c92acb760d0dc366c78f687b81c1e723619d681a157ca16')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r366.g3d460e6-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
