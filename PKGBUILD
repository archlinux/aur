pkgname=opencode-git-bin
pkgver=2.6.4.r422.g8fc3c8b
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.4.r422.g8fc3c8b-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.4.r422.g8fc3c8b/opencode-git-2.6.4.r422.g8fc3c8b-1-x86_64.pkg.tar.zst")
sha256sums=('3672f859ae3a8bb41a8d43152e2083592fde088c353ccc2457dfd3b85144482b')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.4.r422.g8fc3c8b-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
