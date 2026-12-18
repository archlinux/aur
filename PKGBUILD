pkgname=opencode-git-bin
pkgver=2.6.4.r243.g5991b03
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.4.r243.g5991b03-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.4.r243.g5991b03/opencode-git-2.6.4.r243.g5991b03-1-x86_64.pkg.tar.zst")
sha256sums=('10d5b13138ac7b4022b63a26d35cff53ac6877c4e14fcd7fed8729028d1f60d9')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.4.r243.g5991b03-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
