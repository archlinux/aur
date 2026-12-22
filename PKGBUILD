pkgname=opencode-git-bin
pkgver=2.6.7.r120.g6374741
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r120.g6374741-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r120.g6374741/opencode-git-2.6.7.r120.g6374741-1-x86_64.pkg.tar.zst")
sha256sums=('46cdc292b3973f489acbc856b9ed882d67fa06c65d991d34032d1bc4c09cb8f3')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r120.g6374741-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
