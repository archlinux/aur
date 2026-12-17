pkgname=opencode-desktop-git-bin
pkgver=2.6.0.dev.r5405.g2cc0469
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.0.dev.r5406.gca6f669-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.0.dev.r5405.g2cc0469/opencode-desktop-git-2.6.0.dev.r5406.gca6f669-1-x86_64.pkg.tar.zst")
sha256sums=('60df43854ed420ba60c8b64bb8860e924497aa1a221f571ebe20ea0ad09218ea')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.0.dev.r5406.gca6f669-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
