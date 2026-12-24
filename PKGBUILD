pkgname=opencode-git-bin
pkgver=2.6.7.r335.ge3ccd57
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r335.ge3ccd57-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r335.ge3ccd57/opencode-git-2.6.7.r335.ge3ccd57-1-x86_64.pkg.tar.zst")
sha256sums=('4314ebea00ab7f6b97b7e5bdf12cabbb45ec3279164697b1365cd7c3e258e245')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r335.ge3ccd57-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
