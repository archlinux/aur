pkgname=opencode-git-bin
pkgver=2.6.6.r511.gd597251
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r511.gd597251-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r511.gd597251/opencode-git-2.6.6.r511.gd597251-1-x86_64.pkg.tar.zst")
sha256sums=('bb166434178c7bbdd25ee0b6b1164b89155951ae24f2524ce59dc83fe31f477b')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r511.gd597251-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
