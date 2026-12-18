pkgname=opencode-desktop-git-bin
pkgver=2.6.3.dev.r5690.g7884177d
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.3.dev.r5690.g7884177d-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.3.dev.r5690.g7884177d/opencode-desktop-git-2.6.3.dev.r5690.g7884177d-1-x86_64.pkg.tar.zst")
sha256sums=('e2c751fcc4ca104b897ca46de872ee8dbfe92a4688f14699755cb9c02008c52a')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.3.dev.r5690.g7884177d-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
