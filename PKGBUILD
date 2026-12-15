pkgname=opencode-desktop-git-bin
pkgver=2.5.1.dev.r5163.g7a2c18a
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.0.0.dev.r5163.g7a2c18a-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.5.1.dev.r5163.g7a2c18a/opencode-desktop-git-2.0.0.dev.r5163.g7a2c18a-1-x86_64.pkg.tar.zst")
sha256sums=('4a4338b7c555c4ea291f0a6c1c0efe2ce9007b14b8f0380c94dafe5d168a9ae3')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.0.0.dev.r5163.g7a2c18a-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
