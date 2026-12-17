pkgname=opencode-desktop-git-bin
pkgver=2.6.3.dev.r5484.gbaa341e
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.3.dev.r5485.g018e712-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.3.dev.r5484.gbaa341e/opencode-desktop-git-2.6.3.dev.r5485.g018e712-1-x86_64.pkg.tar.zst")
sha256sums=('6ca44f698fcf056a7445cbf2bcba41c1aa39f345c2ec0c5cde8d94126636f110')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.3.dev.r5485.g018e712-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
