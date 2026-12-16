pkgname=opencode-git-bin
pkgver=2.5.1.r5906.g6bca8a4
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5907.gd6b5b71-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5906.g6bca8a4/opencode-git-2.5.1.r5907.gd6b5b71-1-x86_64.pkg.tar.zst")
sha256sums=('1f3c21af7723b0b50a85ba86a3d94e14469482a4c95ea2c66d181c5b80b8156d')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5907.gd6b5b71-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
