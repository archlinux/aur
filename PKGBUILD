pkgname=opencode-git-bin
pkgver=2.7.0.r122.gd2aa137
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r122.gd2aa137-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r122.gd2aa137/opencode-git-2.7.0.r122.gd2aa137-1-x86_64.pkg.tar.zst")
sha256sums=('9aeb62f2f5351f89467c954247a8939b2e4ecedfa76dddc5a41c4e072adc6fc2')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r122.gd2aa137-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
