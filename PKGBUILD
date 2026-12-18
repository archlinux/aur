pkgname=opencode-desktop-git-bin
pkgver=2.6.3.dev.r5501.g5f9e262
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.3.dev.r5501.g5f9e262-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.3.dev.r5501.g5f9e262/opencode-desktop-git-2.6.3.dev.r5501.g5f9e262-1-x86_64.pkg.tar.zst")
sha256sums=('e8c6ef92b8d606957a5fbc0cfc541d00ec99cf546a3bf63740b13a31c04c9273')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.3.dev.r5501.g5f9e262-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
