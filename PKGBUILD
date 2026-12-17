pkgname=opencode-desktop-git-bin
pkgver=2.6.0.dev.r5416.g63c4a2d
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.0.dev.r5416.g63c4a2d-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.0.dev.r5416.g63c4a2d/opencode-desktop-git-2.6.0.dev.r5416.g63c4a2d-1-x86_64.pkg.tar.zst")
sha256sums=('26717a7a96bdc94ab53f3ef9f40cd96f23855a438e75ca0262b248aa0b1f851a')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.0.dev.r5416.g63c4a2d-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
