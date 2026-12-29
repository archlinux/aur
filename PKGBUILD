pkgname=opencode-git-bin
pkgver=2.7.0.r32.gc9304c4
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r32.gc9304c4-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r32.gc9304c4/opencode-git-2.7.0.r32.gc9304c4-1-x86_64.pkg.tar.zst")
sha256sums=('48cbfcc5822d89aee115e71e8eb78c37fde463abde50ebd05ab575d437dcfbe4')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r32.gc9304c4-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
