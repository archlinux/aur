pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4500.g3c61e83
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4503.g121451b-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4500.g3c61e83/opencode-rune-git-0.0.0.dev.r4503.g121451b-1-x86_64.pkg.tar.zst")
sha256sums=('73051c9c086f886e4e8febdc689e454378c0d6dd5575e3e491f7328a9875bec8')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4503.g121451b-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
