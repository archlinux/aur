pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r3860.gd157cd1
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r3860.gd157cd1-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r3860.gd157cd1/opencode-rune-git-0.0.0.dev.r3860.gd157cd1-1-x86_64.pkg.tar.zst")
sha256sums=('6dc3e0296727d96bcdf6a4a9c6aadde9634e20f78adc62699c240b41354854e4')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r3860.gd157cd1-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
