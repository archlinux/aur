pkgname=opencode-git-bin
pkgver=2.6.7.r310.g325012a
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r310.g325012a-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r310.g325012a/opencode-git-2.6.7.r310.g325012a-1-x86_64.pkg.tar.zst")
sha256sums=('071c9f3a91be723204e47b2c179baa8ca18e1c59921cb174ea39e8af2ac5d222')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r310.g325012a-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
