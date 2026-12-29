pkgname=opencode-git-bin
pkgver=2.7.0.r36.g7d0b1b2
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r36.g7d0b1b2-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r36.g7d0b1b2/opencode-git-2.7.0.r36.g7d0b1b2-1-x86_64.pkg.tar.zst")
sha256sums=('49e3f8fced8f35d226a5e7c4aebe19c7d8cba649530b920c5cd9885cdbd8cafd')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r36.g7d0b1b2-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
