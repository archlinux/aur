pkgname=opencode-git-bin
pkgver=2.6.7.r653.g6466e0b
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r653.g6466e0b-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r653.g6466e0b/opencode-git-2.6.7.r653.g6466e0b-1-x86_64.pkg.tar.zst")
sha256sums=('e62470436505457c1692d0882e75215a42db4d270db193d1384d0b06fec4318d')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r653.g6466e0b-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
