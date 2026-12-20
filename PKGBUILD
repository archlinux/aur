pkgname=opencode-git-bin
pkgver=2.6.5.r70.gf439487
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.5.r70.gf439487-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.5.r70.gf439487/opencode-git-2.6.5.r70.gf439487-1-x86_64.pkg.tar.zst")
sha256sums=('9a793150610d2d8a72c1ad595f9e0d3bcaa187931524dee03f9e613925240291')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.5.r70.gf439487-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
