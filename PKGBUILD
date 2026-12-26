pkgname=opencode-git-bin
pkgver=2.6.7.r452.gd9d2a83
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r452.gd9d2a83-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r452.gd9d2a83/opencode-git-2.6.7.r452.gd9d2a83-1-x86_64.pkg.tar.zst")
sha256sums=('26fcde4c2f3a01724129a7aab2ab9470ab22fa98a3e251e698ab96ade4591a99')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r452.gd9d2a83-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
