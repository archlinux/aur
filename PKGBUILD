pkgname=opencode-desktop-git-bin
pkgver=2.6.6.dev.r6486.g15c26f7
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.6.dev.r6486.g15c26f7-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.6.dev.r6486.g15c26f7/opencode-desktop-git-2.6.6.dev.r6486.g15c26f7-1-x86_64.pkg.tar.zst")
sha256sums=('8ac2a266d09ce28f92844519435d3134f174835d1872ce8e4ad28f5615197089')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.6.dev.r6486.g15c26f7-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
