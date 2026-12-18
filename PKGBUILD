pkgname=opencode-desktop-git-bin
pkgver=2.6.3.dev.r5642.g3c017e3
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.3.dev.r5643.ge6ce33e-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.3.dev.r5642.g3c017e3/opencode-desktop-git-2.6.3.dev.r5643.ge6ce33e-1-x86_64.pkg.tar.zst")
sha256sums=('0c9331cb256d806d33dba7d7060d002ddcac61e116018d0263c0bbdf3f4a8257')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.3.dev.r5643.ge6ce33e-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
