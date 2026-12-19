pkgname=opencode-git-bin
pkgver=2.6.4.r344.g6a403e4
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.4.r344.g6a403e4-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.4.r344.g6a403e4/opencode-git-2.6.4.r344.g6a403e4-1-x86_64.pkg.tar.zst")
sha256sums=('19fd449df7ed36c851c61e023f5df4093a0b6f1ed9d101d6efb3927e6862566d')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.4.r344.g6a403e4-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
