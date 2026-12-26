pkgname=opencode-git-bin
pkgver=2.6.7.r430.gd5ff58d
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r430.gd5ff58d-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r430.gd5ff58d/opencode-git-2.6.7.r430.gd5ff58d-1-x86_64.pkg.tar.zst")
sha256sums=('a534664f37d7d6de18fc234d6ef9c43514400f12bc8f95c3f838f3af61b224da')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r430.gd5ff58d-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
