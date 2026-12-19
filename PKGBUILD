pkgname=opencode-desktop-git-bin
pkgver=2.6.4.dev.r6086.gf8f083c
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.4.dev.r6086.gf8f083c-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.4.dev.r6086.gf8f083c/opencode-desktop-git-2.6.4.dev.r6086.gf8f083c-1-x86_64.pkg.tar.zst")
sha256sums=('c0a1bc0904f9a72ee63fdc21f8f3f034d16f1ef069c3fb037733655a3220438f')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.4.dev.r6086.gf8f083c-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
