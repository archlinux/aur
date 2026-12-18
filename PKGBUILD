pkgname=opencode-git-bin
pkgver=2.6.4.r102.g6ef9f04
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.4.r102.g6ef9f04-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.4.r102.g6ef9f04/opencode-git-2.6.4.r102.g6ef9f04-1-x86_64.pkg.tar.zst")
sha256sums=('4ab445628d8423de709a802ddd6e32807497282ddc88c6693f5f2dfa24bb2156')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.4.r102.g6ef9f04-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
