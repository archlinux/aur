pkgname=opencode-git-bin
pkgver=2.6.6.r703.g1d6303e
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r703.g1d6303e-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r703.g1d6303e/opencode-git-2.6.6.r703.g1d6303e-1-x86_64.pkg.tar.zst")
sha256sums=('cb37fcb52644aaa1aeefbc4d10914b95df394dd8e8de1f765205928ea0ce21a9')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r703.g1d6303e-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
