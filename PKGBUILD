pkgname=opencode-desktop-git-bin
pkgver=2.6.4.dev.r5809.g0c25fada
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.4.dev.r5809.g0c25fada-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.4.dev.r5809.g0c25fada/opencode-desktop-git-2.6.4.dev.r5809.g0c25fada-1-x86_64.pkg.tar.zst")
sha256sums=('e4374a6ee7a014b499730f583e932d233e9b35c3a97b13486c5c1d79e9e4b072')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.4.dev.r5809.g0c25fada-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
