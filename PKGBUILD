pkgname=opencode-git-bin
pkgver=2.6.3.r179.g9ebddb9
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.3.r180.gbdca549-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.3.r179.g9ebddb9/opencode-git-2.6.3.r180.gbdca549-1-x86_64.pkg.tar.zst")
sha256sums=('af30c812ff109f74c25cf93d036314139b3e7cd5e605f9a51225bc32b812915c')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.3.r180.gbdca549-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
