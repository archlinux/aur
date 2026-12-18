pkgname=opencode-desktop-git-bin
pkgver=2.6.3.dev.r5653.gf1630e9
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.3.dev.r5653.gf1630e9-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.3.dev.r5653.gf1630e9/opencode-desktop-git-2.6.3.dev.r5653.gf1630e9-1-x86_64.pkg.tar.zst")
sha256sums=('5f3e4f4e759f888e8cdd8c4f3ddfea40fb6140f3e74640718b4d6ff96675d96a')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.3.dev.r5653.gf1630e9-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
