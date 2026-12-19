pkgname=opencode-git-bin
pkgver=2.6.4.r442.g7668a91
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.4.r442.g7668a91-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.4.r442.g7668a91/opencode-git-2.6.4.r442.g7668a91-1-x86_64.pkg.tar.zst")
sha256sums=('8fef3ec36d8b3d814f29374c71c4c072c2962add2d54c47bff005f7c6181a6d3')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.4.r442.g7668a91-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
