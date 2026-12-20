pkgname=opencode-git-bin
pkgver=2.6.6.r217.gd7f3298
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r217.gd7f3298-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r217.gd7f3298/opencode-git-2.6.6.r217.gd7f3298-1-x86_64.pkg.tar.zst")
sha256sums=('fe41e4cb417516fbe86943406c1fafb403b487f18450ff5501ba6ef59c5f8049')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r217.gd7f3298-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
