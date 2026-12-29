pkgname=opencode-git-bin
pkgver=2.6.7.r698.gf8ee256
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r698.gf8ee256-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r698.gf8ee256/opencode-git-2.6.7.r698.gf8ee256-1-x86_64.pkg.tar.zst")
sha256sums=('27ac08e7656286c158529a6bbf517f249d2e63e054ca49a9c033251ba45f3949')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r698.gf8ee256-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
