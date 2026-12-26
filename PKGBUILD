pkgname=opencode-git-bin
pkgver=2.6.7.r424.gdf434c3
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r424.gdf434c3-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r424.gdf434c3/opencode-git-2.6.7.r424.gdf434c3-1-x86_64.pkg.tar.zst")
sha256sums=('d0443becf8495dd586d22030a436f71d1148840c046e5768e960b16479baf011')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r424.gdf434c3-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
