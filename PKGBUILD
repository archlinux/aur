pkgname=opencode-desktop-git-bin
pkgver=2.6.6.dev.r6715.g9566033
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.6.dev.r6715.g9566033-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.6.dev.r6715.g9566033/opencode-desktop-git-2.6.6.dev.r6715.g9566033-1-x86_64.pkg.tar.zst")
sha256sums=('66cf57b3c78fe3d315eb73388b57b6484ef7ec6544266aea60a56cebd350728c')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.6.dev.r6715.g9566033-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
