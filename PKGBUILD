pkgname=opencode-desktop-git-bin
pkgver=2.5.1.dev.r5333.gda9b331
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.5.1.dev.r5335.g5a529a2-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.5.1.dev.r5333.gda9b331/opencode-desktop-git-2.5.1.dev.r5335.g5a529a2-1-x86_64.pkg.tar.zst")
sha256sums=('354f23b7968c838388b5d871808d2f6cc41ad4bd3e589e07c4d08f44b7ff037c')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.5.1.dev.r5335.g5a529a2-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
