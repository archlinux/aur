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
sha256sums=('506eec37d78261255019387407eb58f1dcd7953379446829f9190d8b5c7fb2a2')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r430.gd5ff58d-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
