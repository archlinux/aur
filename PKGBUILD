pkgname=opencode-git-bin
pkgver=2.6.7.r525.gb815325
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r525.gb815325-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r525.gb815325/opencode-git-2.6.7.r525.gb815325-1-x86_64.pkg.tar.zst")
sha256sums=('f4c2f4619424f1d7551f0d3345b32571d00524a547e92a808a38da72e69492b9')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r525.gb815325-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
