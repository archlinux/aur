pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4501.ga014e5b
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4512.g2bcd9ab-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4501.ga014e5b/opencode-rune-git-0.0.0.dev.r4512.g2bcd9ab-1-x86_64.pkg.tar.zst")
sha256sums=('2a47ef1a09e5885126e74634ee5288c46c24de02fbeaf00c2b65c9630125e2b4')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4512.g2bcd9ab-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
