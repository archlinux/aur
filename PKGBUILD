pkgname=opencode-desktop-git-bin
pkgver=2.6.4.dev.r6081.g1cba60e
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.4.dev.r6081.g1cba60e-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.4.dev.r6081.g1cba60e/opencode-desktop-git-2.6.4.dev.r6081.g1cba60e-1-x86_64.pkg.tar.zst")
sha256sums=('ae5c186f34f209b996102ead6e31d5f749d63201515a88011b43d8e6415710d6')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.4.dev.r6081.g1cba60e-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
