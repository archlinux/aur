pkgname=opencode-git-bin
pkgver=2.5.1.r5419.g570b234
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5419.g570b234-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5419.g570b234/opencode-git-2.5.1.r5419.g570b234-1-x86_64.pkg.tar.zst")
sha256sums=('dd7eb77ac1ccf5d8062edfc6068e0c9e18ea0232751971aaffc933aa3c85b35f')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5419.g570b234-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
