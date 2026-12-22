pkgname=opencode-git-bin
pkgver=2.6.6.r708.ge03be79
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r708.ge03be79-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r708.ge03be79/opencode-git-2.6.6.r708.ge03be79-1-x86_64.pkg.tar.zst")
sha256sums=('abb71d088f017399d5df7acb4b9f8848e26a212458d6379224a74720ba2bc1d1')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r708.ge03be79-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
