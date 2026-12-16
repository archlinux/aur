pkgname=opencode-desktop-git-bin
pkgver=2.5.1.dev.r5215.gcbc69dc
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.5.1.dev.r5219.gf0fc98f-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.5.1.dev.r5215.gcbc69dc/opencode-desktop-git-2.5.1.dev.r5219.gf0fc98f-1-x86_64.pkg.tar.zst")
sha256sums=('2a9d0938c2618c8f8279ebf3f5b19af15155da6bede85c42a7dde183cc348653')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.5.1.dev.r5219.gf0fc98f-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
