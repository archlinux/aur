pkgname=opencode-desktop-git-bin
pkgver=2.6.6.dev.r6360.g9b31ada
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.6.dev.r6360.g9b31ada-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.6.dev.r6360.g9b31ada/opencode-desktop-git-2.6.6.dev.r6360.g9b31ada-1-x86_64.pkg.tar.zst")
sha256sums=('cc86e119860018b89ae4b210d0ddd5f79b0d8e21cdf783c8f54f1fffe0b008fe')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.6.dev.r6360.g9b31ada-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
