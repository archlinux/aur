pkgname=opencode-desktop-git-bin
pkgver=2.7.0.dev.r7226.gea29e51
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.7.0.dev.r7226.gea29e51-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.7.0.dev.r7226.gea29e51/opencode-desktop-git-2.7.0.dev.r7226.gea29e51-1-x86_64.pkg.tar.zst")
sha256sums=('3bf3b0219d614ef1d830ca57c91f00da8969fca87f2f0754e3d35a599606870c')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.7.0.dev.r7226.gea29e51-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
