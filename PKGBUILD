pkgname=opencode-git-bin
pkgver=2.6.3.r272.g2de5452
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.3.r272.g2de5452-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.3.r272.g2de5452/opencode-git-2.6.3.r272.g2de5452-1-x86_64.pkg.tar.zst")
sha256sums=('2b3b14ef3393266b458fd012e2b554c1674c20e887018d291b8414e95bcb5d81')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.3.r272.g2de5452-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
