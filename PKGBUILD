pkgname=opencode-desktop-git-bin
pkgver=2.6.5.dev.r6110.gc3a0e3d
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.5.dev.r6110.gc3a0e3d-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.5.dev.r6110.gc3a0e3d/opencode-desktop-git-2.6.5.dev.r6110.gc3a0e3d-1-x86_64.pkg.tar.zst")
sha256sums=('3079085d69a17dc5d66f4c40fd8f4ad9ea1646a7cbb7a1e011de4466807d2789')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.5.dev.r6110.gc3a0e3d-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
