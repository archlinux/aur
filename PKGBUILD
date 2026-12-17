pkgname=opencode-git-bin
pkgver=2.5.1.r5921.g7a5ed55
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5922.ge655db5-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5921.g7a5ed55/opencode-git-2.5.1.r5922.ge655db5-1-x86_64.pkg.tar.zst")
sha256sums=('846ec00cf53404a8d3d4c897731154134d19ede44f616f0059c03d3cd321cb56')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5922.ge655db5-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
