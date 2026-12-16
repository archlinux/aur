pkgname=opencode-desktop-git-bin
pkgver=2.5.1.dev.r5276.g09ffcf7
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.5.1.dev.r5280.g6e383fb-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.5.1.dev.r5276.g09ffcf7/opencode-desktop-git-2.5.1.dev.r5280.g6e383fb-1-x86_64.pkg.tar.zst")
sha256sums=('b6ba908056b425e90292c38a06a550495c5d0e500683b1e1ed7891d35dc44bf9')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.5.1.dev.r5280.g6e383fb-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
