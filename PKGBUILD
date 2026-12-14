pkgname=opencode-desktop-git-bin
pkgver=0.0.0.dev.r5013.gc87e665
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-0.0.0.dev.r5013.gc87e665-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-0.0.0.dev.r5013.gc87e665/opencode-desktop-git-0.0.0.dev.r5013.gc87e665-1-x86_64.pkg.tar.zst")
sha256sums=('26398e7e39a5917346ae6b8d3e434523d5ca50260920c7c777ec66358b6f4221')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-0.0.0.dev.r5013.gc87e665-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
