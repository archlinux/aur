pkgname=opencode-git-bin
pkgver=2.7.0.r44.g294b360
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r44.g294b360-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r44.g294b360/opencode-git-2.7.0.r44.g294b360-1-x86_64.pkg.tar.zst")
sha256sums=('53e81e4d798cd9e46883415cec1c80d39ec7fdda2cfd21c76b71faa5d9ccf4e9')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r44.g294b360-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
