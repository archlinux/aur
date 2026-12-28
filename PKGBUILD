pkgname=opencode-git-bin
pkgver=2.6.7.r622.gcf6bfbe
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r622.gcf6bfbe-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r622.gcf6bfbe/opencode-git-2.6.7.r622.gcf6bfbe-1-x86_64.pkg.tar.zst")
sha256sums=('50d3109612f6761129342ecb60194624b2ec2d08e6971a4df867ab0d53384949')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r622.gcf6bfbe-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
