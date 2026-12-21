pkgname=opencode-git-bin
pkgver=2.6.6.r409.gb018bfb
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r409.gb018bfb-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r409.gb018bfb/opencode-git-2.6.6.r409.gb018bfb-1-x86_64.pkg.tar.zst")
sha256sums=('4d849fb662d7879760ba769f89dd7ebab8172644c6036862af607f60dc6fd14c')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r409.gb018bfb-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
