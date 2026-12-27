pkgname=opencode-desktop-git-bin
pkgver=2.6.7.dev.r7077.gaa53a6c
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.7.dev.r7077.gaa53a6c-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.7.dev.r7077.gaa53a6c/opencode-desktop-git-2.6.7.dev.r7077.gaa53a6c-1-x86_64.pkg.tar.zst")
sha256sums=('e6cc16ad877b35684457c8b20e098d3a5feb3631078eaa32aa88373376d1acf4')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.7.dev.r7077.gaa53a6c-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
