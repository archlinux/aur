pkgname=opencode-git-bin
pkgver=2.6.7.r453.ge5388c7
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r453.ge5388c7-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r453.ge5388c7/opencode-git-2.6.7.r453.ge5388c7-1-x86_64.pkg.tar.zst")
sha256sums=('445911363e2cade896eb62493b72c524581b6d17c5500366b2ca6e0f2d071136')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r453.ge5388c7-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
