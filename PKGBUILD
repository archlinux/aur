pkgname=opencode-desktop-git-bin
pkgver=2.5.1.dev.r5161.gbc56cac
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.0.0.dev.r5162.g0887170-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.5.1.dev.r5161.gbc56cac/opencode-desktop-git-2.0.0.dev.r5162.g0887170-1-x86_64.pkg.tar.zst")
sha256sums=('36bc442065110a1828cb2d2da72d521d301580b6bb7d35940b336d141eda33da')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.0.0.dev.r5162.g0887170-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
