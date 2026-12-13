pkgname=opencode-git-bin
pkgver=2.5.1.r5422.g1477694
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5422.g1477694-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5422.g1477694/opencode-git-2.5.1.r5422.g1477694-1-x86_64.pkg.tar.zst")
sha256sums=('b70891be070c451946b840f0c663d8770d3744ded8881c8d0520b13cd5b0776c')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5422.g1477694-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
