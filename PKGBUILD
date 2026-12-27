pkgname=opencode-desktop-git-bin
pkgver=2.6.7.dev.r7034.g20ad573
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.7.dev.r7034.g20ad573-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.7.dev.r7034.g20ad573/opencode-desktop-git-2.6.7.dev.r7034.g20ad573-1-x86_64.pkg.tar.zst")
sha256sums=('6385bfd5dfe761357451e98e874c1f013440612a597d08c4a8826aa0f7ee6ceb')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.7.dev.r7034.g20ad573-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
