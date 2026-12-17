pkgname=opencode-desktop-git-bin
pkgver=2.6.0.dev.r5385.gd37b10c
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.0.dev.r5385.gd37b10c-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.0.dev.r5385.gd37b10c/opencode-desktop-git-2.6.0.dev.r5385.gd37b10c-1-x86_64.pkg.tar.zst")
sha256sums=('2d60faed5614d264e39b05c4225ed5219f67f9cdf8fbcf5eafc3e8ad87f3f89b')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.0.dev.r5385.gd37b10c-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
