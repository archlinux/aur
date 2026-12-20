pkgname=opencode-desktop-git-bin
pkgver=2.6.5.dev.r6153.g7f58934
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.5.dev.r6153.g7f58934-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.5.dev.r6153.g7f58934/opencode-desktop-git-2.6.5.dev.r6153.g7f58934-1-x86_64.pkg.tar.zst")
sha256sums=('82374594163b7fa741cca99432347cbfe2b1c90b6a55ab5b9d1dce9fccc30944')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.5.dev.r6153.g7f58934-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
