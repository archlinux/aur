pkgname=opencode-desktop-git-bin
pkgver=2.5.1.dev.r5197.gf4821c9
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.5.1.dev.r5197.gf4821c9-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.5.1.dev.r5197.gf4821c9/opencode-desktop-git-2.5.1.dev.r5197.gf4821c9-1-x86_64.pkg.tar.zst")
sha256sums=('83bb920b9d6658669205b3f599b378141a4fd479f701b1f4b4d195bbcb43d572')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.5.1.dev.r5197.gf4821c9-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
