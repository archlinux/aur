pkgname=opencode-desktop-git-bin
pkgver=0.0.0.dev.r5078.g99632c6
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-0.0.0.dev.r5078.g99632c6-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-0.0.0.dev.r5078.g99632c6/opencode-desktop-git-0.0.0.dev.r5078.g99632c6-1-x86_64.pkg.tar.zst")
sha256sums=('1cb47dc7ffd70f06a1516f042cd1b3b00339b2f2053198381b7bbc36118f0ba5')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-0.0.0.dev.r5078.g99632c6-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
