pkgname=opencode-desktop-git-bin
pkgver=2.6.1.dev.r5430.g6c368bc
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.1.dev.r5431.gf7fc66e-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.1.dev.r5430.g6c368bc/opencode-desktop-git-2.6.1.dev.r5431.gf7fc66e-1-x86_64.pkg.tar.zst")
sha256sums=('bafde18dead04f7f6403c1caed61b4e3bcf0ec6a99c6869ea923a1e471119ba8')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.1.dev.r5431.gf7fc66e-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
