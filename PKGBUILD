pkgname=opencode-desktop-git-bin
pkgver=2.6.7.dev.r6932.g150ca2f
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.7.dev.r6932.g150ca2f-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.7.dev.r6932.g150ca2f/opencode-desktop-git-2.6.7.dev.r6932.g150ca2f-1-x86_64.pkg.tar.zst")
sha256sums=('a4fc6853105f6758ceb66e9c0ec9b1f36f136a3fdc69bb6bbb0330f6612deffe')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.7.dev.r6932.g150ca2f-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
