pkgname=opencode-git-bin
pkgver=2.6.6.r313.g46805af
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r313.g46805af-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r313.g46805af/opencode-git-2.6.6.r313.g46805af-1-x86_64.pkg.tar.zst")
sha256sums=('9f795c28ac6ddbf6364227274fa6d8971a5c5130ac68e7e77a64f158b03b3240')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r313.g46805af-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
