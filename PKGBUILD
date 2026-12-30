pkgname=opencode-desktop-git-bin
pkgver=2.7.0.dev.r7184.gdb240d0
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.7.0.dev.r7184.gdb240d0-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.7.0.dev.r7184.gdb240d0/opencode-desktop-git-2.7.0.dev.r7184.gdb240d0-1-x86_64.pkg.tar.zst")
sha256sums=('b76e2fbdd04fe5e3f9ab1fc50bc70b3bf552ddf0fe8c40dd73dc5d4eb05f3d8b')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.7.0.dev.r7184.gdb240d0-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
