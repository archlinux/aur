pkgname=opencode-git-bin
pkgver=2.6.4.r334.g727126f
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.4.r334.g727126f-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.4.r334.g727126f/opencode-git-2.6.4.r334.g727126f-1-x86_64.pkg.tar.zst")
sha256sums=('92b97b1666502a01afe171eedb74535688ac3a593ec95c8401462cfb13b2e6ac')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.4.r334.g727126f-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
