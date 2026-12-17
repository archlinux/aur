pkgname=opencode-desktop-git-bin
pkgver=2.6.0.dev.r5408.ga720f4f
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.0.dev.r5408.ga720f4f-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.0.dev.r5408.ga720f4f/opencode-desktop-git-2.6.0.dev.r5408.ga720f4f-1-x86_64.pkg.tar.zst")
sha256sums=('4274ac1dacf57779ba4ddfd4b1715b7179ec2d68c1f243709cea72a20a7a4b5d')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.0.dev.r5408.ga720f4f-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
