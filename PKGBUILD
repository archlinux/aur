pkgname=opencode-git-bin
pkgver=2.7.0.r173.g088393d
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r173.g088393d-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r173.g088393d/opencode-git-2.7.0.r173.g088393d-1-x86_64.pkg.tar.zst")
sha256sums=('f9b01b6530a8df72efa3a240eeb337b383259947aca9cf2a9ea0fc7f2c906126')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r173.g088393d-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
