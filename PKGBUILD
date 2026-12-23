pkgname=opencode-git-bin
pkgver=2.6.7.r243.g176e95d
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r243.g176e95d-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r243.g176e95d/opencode-git-2.6.7.r243.g176e95d-1-x86_64.pkg.tar.zst")
sha256sums=('2dab8c64d9b4aa03c2448fb71e9d7bf64fb8f60e504c2b39ffb4c3315e665973')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r243.g176e95d-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
