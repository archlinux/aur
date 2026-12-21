pkgname=opencode-git-bin
pkgver=2.6.6.r445.gc0cba03
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r445.gc0cba03-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r445.gc0cba03/opencode-git-2.6.6.r445.gc0cba03-1-x86_64.pkg.tar.zst")
sha256sums=('03c4e4750bca1b1f7b13255f3e83b72a8fde3c8adc5bf7b92d522161959d3bd0')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r445.gc0cba03-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
