pkgname=opencode-desktop-git-bin
pkgver=2.6.4.dev.r5711.gfe98536
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.4.dev.r5711.gfe98536-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.4.dev.r5711.gfe98536/opencode-desktop-git-2.6.4.dev.r5711.gfe98536-1-x86_64.pkg.tar.zst")
sha256sums=('d6f9bc12f49f32b490d256e8ac210e3afa02ce477b7f56188d0ea5be6d49c045')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.4.dev.r5711.gfe98536-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
