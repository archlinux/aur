pkgname=opencode-git-bin
pkgver=2.6.1.r73.gf158b6e
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.1.r74.g07a0ab6-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.1.r73.gf158b6e/opencode-git-2.6.1.r74.g07a0ab6-1-x86_64.pkg.tar.zst")
sha256sums=('d8712ccca31dd74e55a13552c16e8a4c72dcfb88284b25305e62f3d0b7a1a298')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.1.r74.g07a0ab6-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
