pkgname=opencode-desktop-git-bin
pkgver=2.6.6.dev.r6599.ga45a840
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.6.dev.r6599.ga45a840-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.6.dev.r6599.ga45a840/opencode-desktop-git-2.6.6.dev.r6599.ga45a840-1-x86_64.pkg.tar.zst")
sha256sums=('c9bd00627f83a4c1d31bc02047f11a9cee920111ac61128db6057767d93a50b3')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.6.dev.r6599.ga45a840-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
