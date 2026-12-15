pkgname=opencode-desktop-git-bin
pkgver=2.5.1.dev.r5173.gc2f410b
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.5.1.dev.r5178.gbb97d8e-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.5.1.dev.r5173.gc2f410b/opencode-desktop-git-2.5.1.dev.r5178.gbb97d8e-1-x86_64.pkg.tar.zst")
sha256sums=('05f62ad9e061217aabd39ea21599a5aff2e95eadac6344b162f98389a7a72e08')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.5.1.dev.r5178.gbb97d8e-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
