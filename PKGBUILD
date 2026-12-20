pkgname=opencode-desktop-git-bin
pkgver=2.6.6.dev.r6273.g2c89eec
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.6.dev.r6273.g2c89eec-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.6.dev.r6273.g2c89eec/opencode-desktop-git-2.6.6.dev.r6273.g2c89eec-1-x86_64.pkg.tar.zst")
sha256sums=('b6e67a6118297f8a4b4b2051ed7b7c77e73f3aed908782ae00239e208fbaa741')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.6.dev.r6273.g2c89eec-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
