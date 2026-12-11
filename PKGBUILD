pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4617.g6b3a5fa
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4619.gc67d948-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4617.g6b3a5fa/opencode-rune-git-0.0.0.dev.r4619.gc67d948-1-x86_64.pkg.tar.zst")
sha256sums=('ae79e9847b46363f4ed93a68c8a6b92b2b9c347d01257a7ae080544707d5ae58')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4619.gc67d948-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
