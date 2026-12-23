pkgname=opencode-git-bin
pkgver=2.6.7.r298.g2b98e61
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r298.g2b98e61-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r298.g2b98e61/opencode-git-2.6.7.r298.g2b98e61-1-x86_64.pkg.tar.zst")
sha256sums=('ccbf06725a6b10c3c61402d183ecfeccc3d3bed860e7de14ec063e26f626f9e7')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r298.g2b98e61-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
