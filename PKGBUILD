pkgname=opencode-desktop-git-bin
pkgver=2.5.1.dev.r5178.gbb97d8e
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.5.1.dev.r5180.gaead65c-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.5.1.dev.r5178.gbb97d8e/opencode-desktop-git-2.5.1.dev.r5180.gaead65c-1-x86_64.pkg.tar.zst")
sha256sums=('3679eb733deb1b59d8c72d940923955038f4d00183ab929122b59e5ff67253db')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.5.1.dev.r5180.gaead65c-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
