pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4314.g4d09c8b
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4314.g4d09c8b-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4314.g4d09c8b/opencode-rune-git-0.0.0.dev.r4314.g4d09c8b-1-x86_64.pkg.tar.zst")
sha256sums=('643870fc6487ecbdd05430c5ed02e177d310d223fa9d721e72c9ffac1d321012')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4314.g4d09c8b-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
