pkgname=opencode-git-bin
pkgver=2.7.0.r328.ga195f72
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r328.ga195f72-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r328.ga195f72/opencode-git-2.7.0.r328.ga195f72-1-x86_64.pkg.tar.zst")
sha256sums=('1481874205812842ad09d2a40f6b08e465d890a14605b10b887c32eb9977a0ac')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r328.ga195f72-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
