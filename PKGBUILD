pkgname=opencode-desktop-git-bin
pkgver=2.6.6.dev.r6424.gc7bf632
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.6.dev.r6424.gc7bf632-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.6.dev.r6424.gc7bf632/opencode-desktop-git-2.6.6.dev.r6424.gc7bf632-1-x86_64.pkg.tar.zst")
sha256sums=('c56d625449b0231e92f483f509bbae6fffd156b7fee34e753abfb7350ba70a8c')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.6.dev.r6424.gc7bf632-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
