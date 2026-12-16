pkgname=opencode-desktop-git-bin
pkgver=2.5.1.dev.r5267.g98fc181
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.5.1.dev.r5270.gbf43af1-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.5.1.dev.r5267.g98fc181/opencode-desktop-git-2.5.1.dev.r5270.gbf43af1-1-x86_64.pkg.tar.zst")
sha256sums=('cfc365f302702b6ec3ecf47605fd7eeaff051b4836696cef03e37cc671deb785')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.5.1.dev.r5270.gbf43af1-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
