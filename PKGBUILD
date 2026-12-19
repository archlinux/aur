pkgname=opencode-desktop-git-bin
pkgver=2.6.4.dev.r6089.g1002f97
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.4.dev.r6089.g1002f97-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.4.dev.r6089.g1002f97/opencode-desktop-git-2.6.4.dev.r6089.g1002f97-1-x86_64.pkg.tar.zst")
sha256sums=('cab48cce5d97956eee20041d7ebbbf3e28082e29cf17db7e1bff9780890945ea')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.4.dev.r6089.g1002f97-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
