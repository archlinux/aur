pkgname=opencode-git-bin
pkgver=2.6.6.r124.g974553a
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r124.g974553a-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r124.g974553a/opencode-git-2.6.6.r124.g974553a-1-x86_64.pkg.tar.zst")
sha256sums=('70915f90666867f402dc20ce2f1a2b76d2d13da591cdf321ac918000b5213c0c')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r124.g974553a-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
