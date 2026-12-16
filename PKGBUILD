pkgname=opencode-desktop-git-bin
pkgver=2.5.1.dev.r5313.g08e7bb4
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.5.1.dev.r5315.gd6b5b71-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.5.1.dev.r5313.g08e7bb4/opencode-desktop-git-2.5.1.dev.r5315.gd6b5b71-1-x86_64.pkg.tar.zst")
sha256sums=('54588fd876565fc93dd958bddbeed5c48e8959d4e4d1d24ff25096e8b26c0bcd')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.5.1.dev.r5315.gd6b5b71-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
