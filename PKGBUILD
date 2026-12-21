pkgname=opencode-desktop-git-bin
pkgver=2.6.6.dev.r6462.gadd950e
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.6.dev.r6462.gadd950e-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.6.dev.r6462.gadd950e/opencode-desktop-git-2.6.6.dev.r6462.gadd950e-1-x86_64.pkg.tar.zst")
sha256sums=('1fb49c32912b5c691a190dc7150d72cb3c4e92ff09905038a1593a604cbfafaa')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.6.dev.r6462.gadd950e-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
