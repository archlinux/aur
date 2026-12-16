pkgname=opencode-git-bin
pkgver=2.5.1.r5829.gbcd97de
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5830.g0816d47-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5829.gbcd97de/opencode-git-2.5.1.r5830.g0816d47-1-x86_64.pkg.tar.zst")
sha256sums=('d8b10d4f0dab4cebf92b778f8f1cbacb94d3f22acfebbd0d27a23b88d3f61c93')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5830.g0816d47-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
