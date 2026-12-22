pkgname=opencode-desktop-git-bin
pkgver=2.6.7.dev.r6918.g00f85d1
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.7.dev.r6918.g00f85d1-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.7.dev.r6918.g00f85d1/opencode-desktop-git-2.6.7.dev.r6918.g00f85d1-1-x86_64.pkg.tar.zst")
sha256sums=('3bf91c95200aae5d885c8d102bb12b10c457053c5d6b1f7b3c206dac58a1787c')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.7.dev.r6918.g00f85d1-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
