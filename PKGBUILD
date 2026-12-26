pkgname=opencode-git-bin
pkgver=2.6.7.r455.g781a52d
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r455.g781a52d-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r455.g781a52d/opencode-git-2.6.7.r455.g781a52d-1-x86_64.pkg.tar.zst")
sha256sums=('a6c15ec3a25eac2bd8f03b21bd6278e114ff12cd1c96a28149fea63122366a9c')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r455.g781a52d-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
