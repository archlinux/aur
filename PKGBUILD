pkgname=opencode-git-bin
pkgver=2.6.6.r37.g813dbd4
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r37.g813dbd4-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r37.g813dbd4/opencode-git-2.6.6.r37.g813dbd4-1-x86_64.pkg.tar.zst")
sha256sums=('b0e69a4b708756d3fc6f592929f6a6b1303282d0dd118a016d0e3d8ed0a564a5')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r37.g813dbd4-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
