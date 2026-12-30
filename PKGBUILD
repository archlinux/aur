pkgname=opencode-desktop-git-bin
pkgver=2.7.0.dev.r7170.g83534c7
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.7.0.dev.r7170.g83534c7-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.7.0.dev.r7170.g83534c7/opencode-desktop-git-2.7.0.dev.r7170.g83534c7-1-x86_64.pkg.tar.zst")
sha256sums=('5e84613d2613a64a18ab217e2579d307226d03e4a1086274dd0707bfe6ddd058')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.7.0.dev.r7170.g83534c7-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
