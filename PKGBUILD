pkgname=opencode-git-bin
pkgver=2.5.1.r5803.gba0ee83
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5804.gb81f4f6-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5803.gba0ee83/opencode-git-2.5.1.r5804.gb81f4f6-1-x86_64.pkg.tar.zst")
sha256sums=('3a31988330a8d4900ae4b9e238f71e0d7ca5125e610424654bfa8fd3bf1a3138')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5804.gb81f4f6-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
