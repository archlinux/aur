pkgname=opencode-git-bin
pkgver=2.6.7.r462.g6ac0c4a
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r462.g6ac0c4a-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r462.g6ac0c4a/opencode-git-2.6.7.r462.g6ac0c4a-1-x86_64.pkg.tar.zst")
sha256sums=('946403cd41c7bf2b450317b9e402c4e35a840aba9eb7031549a09fa4b446efa1')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r462.g6ac0c4a-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
