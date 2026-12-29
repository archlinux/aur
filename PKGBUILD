pkgname=opencode-git-bin
pkgver=2.6.7.r689.g73a69a1
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r689.g73a69a1-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r689.g73a69a1/opencode-git-2.6.7.r689.g73a69a1-1-x86_64.pkg.tar.zst")
sha256sums=('c9a9cfc7008606b261c8428dc8676344a91d840a9becf4839e8fb89d6584bd4c')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r689.g73a69a1-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
