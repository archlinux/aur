pkgname=opencode-git-bin
pkgver=2.6.4.r129.g49783e0
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.4.r129.g49783e0-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.4.r129.g49783e0/opencode-git-2.6.4.r129.g49783e0-1-x86_64.pkg.tar.zst")
sha256sums=('d23a6c9bb8d51b86f5d5c427c5fdb127aaa2676be861c25f5b3a5a2ab610995a')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.4.r129.g49783e0-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
