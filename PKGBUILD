pkgname=opencode-desktop-git-bin
pkgver=2.6.1.dev.r5454.g98c0097
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.1.dev.r5457.g3c864f8-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.1.dev.r5454.g98c0097/opencode-desktop-git-2.6.1.dev.r5457.g3c864f8-1-x86_64.pkg.tar.zst")
sha256sums=('e1a58c978d204aabb724f385642868a328e7a91882aa790558820873244e2d28')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.1.dev.r5457.g3c864f8-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
