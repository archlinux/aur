pkgname=opencode-desktop-git-bin
pkgver=2.6.6.dev.r6338.gd8a3f1f
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.6.dev.r6338.gd8a3f1f-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.6.dev.r6338.gd8a3f1f/opencode-desktop-git-2.6.6.dev.r6338.gd8a3f1f-1-x86_64.pkg.tar.zst")
sha256sums=('e02aef1060a6c767630ea5a6d4be8338b91ebdedec6c5ba4cda61e6faa716d7c')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.6.dev.r6338.gd8a3f1f-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
