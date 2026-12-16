pkgname=opencode-desktop-git-bin
pkgver=2.5.1.dev.r5245.gdbffa28
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.5.1.dev.r5246.gc74d881-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.5.1.dev.r5245.gdbffa28/opencode-desktop-git-2.5.1.dev.r5246.gc74d881-1-x86_64.pkg.tar.zst")
sha256sums=('514c8912269f19a3c597b310f2930e59f34a202168b11cde180b452de82e89f5')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.5.1.dev.r5246.gc74d881-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
