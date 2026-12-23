pkgname=opencode-git-bin
pkgver=2.6.7.r251.g6732689
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r251.g6732689-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r251.g6732689/opencode-git-2.6.7.r251.g6732689-1-x86_64.pkg.tar.zst")
sha256sums=('31400dba05bae9e1d8b53e136aa48a2f67419d6ad62c0acac2e4e63f216422de')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r251.g6732689-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
