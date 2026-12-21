pkgname=opencode-git-bin
pkgver=2.6.6.r439.g2c737ba
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r439.g2c737ba-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r439.g2c737ba/opencode-git-2.6.6.r439.g2c737ba-1-x86_64.pkg.tar.zst")
sha256sums=('2b60a6b678df3fe8c23629b5332a1a88845e819fc3bf23ce854f426cb52fe0ff')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r439.g2c737ba-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
