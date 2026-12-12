pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4778.g2a89a7f
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4778.g2a89a7f-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4778.g2a89a7f/opencode-rune-git-0.0.0.dev.r4778.g2a89a7f-1-x86_64.pkg.tar.zst")
sha256sums=('73c2a8fb8728c3a7fdbe05dfe6c79369e17801e6125628dc130b455ecb68230b')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4778.g2a89a7f-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
