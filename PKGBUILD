pkgname=opencode-git-bin
pkgver=2.6.1.r62.g40180eb
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.1.r62.g40180eb-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.1.r62.g40180eb/opencode-git-2.6.1.r62.g40180eb-1-x86_64.pkg.tar.zst")
sha256sums=('84204fbdeea4111c10d5dfac47a8c2d474d29099b5cefec1d80f7ac5a3e80a49')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.1.r62.g40180eb-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
