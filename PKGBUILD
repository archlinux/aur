pkgname=opencode-git-bin
pkgver=2.6.4.r264.g5114751
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.4.r264.g5114751-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.4.r264.g5114751/opencode-git-2.6.4.r264.g5114751-1-x86_64.pkg.tar.zst")
sha256sums=('2c1a398291f325932886148096532f94f270f18b0d8c6d4782b0e95a98ba46eb')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.4.r264.g5114751-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
