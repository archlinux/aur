pkgname=opencode-git-bin
pkgver=2.6.6.r46.gb31fddf
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r46.gb31fddf-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r46.gb31fddf/opencode-git-2.6.6.r46.gb31fddf-1-x86_64.pkg.tar.zst")
sha256sums=('b7aa87585533013e15d2afd9f25d5fdc1f3a9095b7f884d3c5af055a876834f3')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r46.gb31fddf-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
