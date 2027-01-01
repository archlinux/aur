pkgname=opencode-git-bin
pkgver=2.7.0.r270.gd2ace48
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r270.gd2ace48-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r270.gd2ace48/opencode-git-2.7.0.r270.gd2ace48-1-x86_64.pkg.tar.zst")
sha256sums=('3801d99780548448fd89ee3ea8a237d32e3276e612205acf1d3587b30a0871c7')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r270.gd2ace48-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
