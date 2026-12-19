pkgname=opencode-desktop-git-bin
pkgver=2.6.4.dev.r6043.g3c8909c
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.4.dev.r6043.g3c8909c-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.4.dev.r6043.g3c8909c/opencode-desktop-git-2.6.4.dev.r6043.g3c8909c-1-x86_64.pkg.tar.zst")
sha256sums=('9a54089d564b4aa7e4c6a21e2dae7c644a1b72ed5c0b24e11e22d996bdacfd46')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.4.dev.r6043.g3c8909c-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
