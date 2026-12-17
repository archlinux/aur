pkgname=opencode-git-bin
pkgver=2.6.1.r61.g98c0097
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.1.r61.g98c0097-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.1.r61.g98c0097/opencode-git-2.6.1.r61.g98c0097-1-x86_64.pkg.tar.zst")
sha256sums=('c3cf85e6301b4dc1154b4c87b30721f37a4c9199f8df9a415a837ff6c26840e8')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.1.r61.g98c0097-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
