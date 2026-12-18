pkgname=opencode-git-bin
pkgver=2.6.3.r236.g5bb442b
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.3.r237.g7448fd9-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.3.r236.g5bb442b/opencode-git-2.6.3.r237.g7448fd9-1-x86_64.pkg.tar.zst")
sha256sums=('855014c7e664cf8df7b8d89c1010cf41a587a7390fae123b2fd425aa0cbdaeee')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.3.r237.g7448fd9-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
