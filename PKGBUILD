pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4746.ge4c55b4
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4746.ge4c55b4-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4746.ge4c55b4/opencode-rune-git-0.0.0.dev.r4746.ge4c55b4-1-x86_64.pkg.tar.zst")
sha256sums=('3219667ec1e3ebaf6b5a1e03b218118d114e9ade03067a4cad593dd193af7b2f')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4746.ge4c55b4-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
