pkgname=opencode-desktop-git-bin
pkgver=2.6.1.dev.r5435.g1e5768a
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.1.dev.r5435.g1e5768a-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.1.dev.r5435.g1e5768a/opencode-desktop-git-2.6.1.dev.r5435.g1e5768a-1-x86_64.pkg.tar.zst")
sha256sums=('605fbe0e010beb134cd196e47f1f4dddbbfe6331ab2a9053e372835d0b7c9b98')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.1.dev.r5435.g1e5768a-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
