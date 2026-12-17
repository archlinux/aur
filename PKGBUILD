pkgname=opencode-desktop-git-bin
pkgver=2.6.1.dev.r5440.ge5d6b27
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.1.dev.r5440.ge5d6b27-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.1.dev.r5440.ge5d6b27/opencode-desktop-git-2.6.1.dev.r5440.ge5d6b27-1-x86_64.pkg.tar.zst")
sha256sums=('aedaee00cb6bdd87edbcf2d39dada2eeabe81d2e5112a05302cbec67171ac10a')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.1.dev.r5440.ge5d6b27-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
