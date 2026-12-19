pkgname=opencode-git-bin
pkgver=2.6.4.r440.ga1616e7
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.4.r440.ga1616e7-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.4.r440.ga1616e7/opencode-git-2.6.4.r440.ga1616e7-1-x86_64.pkg.tar.zst")
sha256sums=('1e9ecf0b74b3972ad923d2c2ac75ae9ffb04b254e3e9b70655364f595eea2c1c')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.4.r440.ga1616e7-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
