pkgname=opencode-git-bin
pkgver=2.5.1.r5949.g34ea9c2
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5949.g34ea9c2-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5949.g34ea9c2/opencode-git-2.5.1.r5949.g34ea9c2-1-x86_64.pkg.tar.zst")
sha256sums=('bdb6e95d3dbea57a65b9973f62aca4f3fb117d62f72c6315e8c16e5868aaaadc')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5949.g34ea9c2-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
