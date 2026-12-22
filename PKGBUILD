pkgname=opencode-desktop-git-bin
pkgver=2.6.6.dev.r6820.g6d2a5ab
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.6.dev.r6820.g6d2a5ab-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.6.dev.r6820.g6d2a5ab/opencode-desktop-git-2.6.6.dev.r6820.g6d2a5ab-1-x86_64.pkg.tar.zst")
sha256sums=('1e9e23d742a20df20fb43c4fdf8a4c4a7941da8ace32d85863d407bf4350e73b')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.6.dev.r6820.g6d2a5ab-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
