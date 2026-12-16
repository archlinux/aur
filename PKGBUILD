pkgname=opencode-desktop-git-bin
pkgver=2.5.1.dev.r5235.g08d8645
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.5.1.dev.r5242.gd653539-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.5.1.dev.r5235.g08d8645/opencode-desktop-git-2.5.1.dev.r5242.gd653539-1-x86_64.pkg.tar.zst")
sha256sums=('9d188d7124ede505176df1f1709d1e1e5958510533ce342dc6f1a79f05dcc181')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.5.1.dev.r5242.gd653539-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
