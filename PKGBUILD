pkgname=opencode-git-bin
pkgver=2.6.0.r24.ga684ed7
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.0.r26.g6be49d8-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.0.r24.ga684ed7/opencode-git-2.6.0.r26.g6be49d8-1-x86_64.pkg.tar.zst")
sha256sums=('8777b3645447187ef18ad372b4e9ecf3e2290f13d91a7f55867aa4ea797a3e43')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.0.r26.g6be49d8-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
