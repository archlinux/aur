pkgname=opencode-desktop-git-bin
pkgver=2.6.7.dev.r7086.gd538749
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.7.dev.r7086.gd538749-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.7.dev.r7086.gd538749/opencode-desktop-git-2.6.7.dev.r7086.gd538749-1-x86_64.pkg.tar.zst")
sha256sums=('9f5ae9b5cbcf366603bcb8e3efdc42f5d19a68872c3f2741b663f9fd29bffe1c')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.7.dev.r7086.gd538749-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
