pkgname=opencode-git-bin
pkgver=2.6.7.r137.g34c8ee1
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r137.g34c8ee1-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r137.g34c8ee1/opencode-git-2.6.7.r137.g34c8ee1-1-x86_64.pkg.tar.zst")
sha256sums=('0af6d2abf58b13abbfa3a59a838a61ba7888318163fdf7e616116c967270aae9')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r137.g34c8ee1-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
