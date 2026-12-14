pkgname=opencode-desktop-git-bin
pkgver=0.0.0.dev.r5029.gb32ca1e
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-0.0.0.dev.r5029.gb32ca1e-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-0.0.0.dev.r5029.gb32ca1e/opencode-desktop-git-0.0.0.dev.r5029.gb32ca1e-1-x86_64.pkg.tar.zst")
sha256sums=('bc0ac0c96c9634cbd735c132f78bdf7d5bd9e8f113ab0d6c46ee07621a9545b7')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-0.0.0.dev.r5029.gb32ca1e-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
