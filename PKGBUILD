pkgname=opencode-git-bin
pkgver=2.6.4.r17.g8703665
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.4.r17.g8703665-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.4.r17.g8703665/opencode-git-2.6.4.r17.g8703665-1-x86_64.pkg.tar.zst")
sha256sums=('a6d98eb022b427918b2221add0f7a5d8f4bdc896962d4bc6cf3c3761918d1f10')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.4.r17.g8703665-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
