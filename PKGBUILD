pkgname=opencode-git-bin
pkgver=2.6.3.r61.g5f9e262
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.3.r61.g5f9e262-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.3.r61.g5f9e262/opencode-git-2.6.3.r61.g5f9e262-1-x86_64.pkg.tar.zst")
sha256sums=('365ef4a2c16c44e304ebd6cf6be3686af9cfb0d14169836c0654297726d84a6b')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.3.r61.g5f9e262-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
