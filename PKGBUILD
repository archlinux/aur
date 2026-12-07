pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r3833.g4c3ffcb
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r3833.g4c3ffcb-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r3833.g4c3ffcb/opencode-rune-git-0.0.0.dev.r3833.g4c3ffcb-1-x86_64.pkg.tar.zst")
sha256sums=('845a140f9e9e65f9715d55d7a6446f2eec9a789db0d2d27d70dd12c4e52bf920')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r3833.g4c3ffcb-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
