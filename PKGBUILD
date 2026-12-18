pkgname=opencode-desktop-git-bin
pkgver=2.6.3.dev.r5681.g82bf272
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.3.dev.r5681.g82bf272-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.3.dev.r5681.g82bf272/opencode-desktop-git-2.6.3.dev.r5681.g82bf272-1-x86_64.pkg.tar.zst")
sha256sums=('dadbf8d53a4d411cd4eafbe7fc37978db13043d3985ca9af3d83a98b7a4dd9fa')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.3.dev.r5681.g82bf272-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
