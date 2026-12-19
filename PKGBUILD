pkgname=opencode-git-bin
pkgver=2.6.4.r435.g574df6f
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.4.r435.g574df6f-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.4.r435.g574df6f/opencode-git-2.6.4.r435.g574df6f-1-x86_64.pkg.tar.zst")
sha256sums=('aedd28569924cd8b540081a5675aead8e2e04eb32f785ed4b7735b25737ca64c')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.4.r435.g574df6f-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
