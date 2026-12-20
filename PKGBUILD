pkgname=opencode-git-bin
pkgver=2.6.6.r173.g9fe27a8
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r173.g9fe27a8-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r173.g9fe27a8/opencode-git-2.6.6.r173.g9fe27a8-1-x86_64.pkg.tar.zst")
sha256sums=('e67fdb46ee67729cdc9074ed48f8cfec07de8dab590f3853900c0bfe7fa06c3e')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r173.g9fe27a8-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
