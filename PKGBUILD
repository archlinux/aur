pkgname=opencode-git-bin
pkgver=2.6.4.r157.ga94e5ca
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.4.r157.ga94e5ca-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.4.r157.ga94e5ca/opencode-git-2.6.4.r157.ga94e5ca-1-x86_64.pkg.tar.zst")
sha256sums=('f0e7db2b9d9e2bdc2ce68120caa6baf245bbd805aa279b3649e4ea50d5fe11ae')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.4.r157.ga94e5ca-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
