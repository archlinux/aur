pkgname=opencode-desktop-git-bin
pkgver=2.5.1.dev.r5323.g74437c1
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.5.1.dev.r5327.g7a5ed55-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.5.1.dev.r5323.g74437c1/opencode-desktop-git-2.5.1.dev.r5327.g7a5ed55-1-x86_64.pkg.tar.zst")
sha256sums=('b54e32ec27d156f167bb3713f2a90476f6fe7c2cf76753062d08a44a4111a305')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.5.1.dev.r5327.g7a5ed55-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
