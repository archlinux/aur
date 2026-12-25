pkgname=opencode-git-bin
pkgver=2.6.7.r403.geeb0de1
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r403.geeb0de1-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r403.geeb0de1/opencode-git-2.6.7.r403.geeb0de1-1-x86_64.pkg.tar.zst")
sha256sums=('0699b2c419059be7633db69b7380e6cde2202d2cbcae15f596e56320dd21b5cd')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r403.geeb0de1-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
