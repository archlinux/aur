pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4620.g4e4670e
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4622.g602146d-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4620.g4e4670e/opencode-rune-git-0.0.0.dev.r4622.g602146d-1-x86_64.pkg.tar.zst")
sha256sums=('b00e0857699e39c24732613b12c99f0f9ebadcff51a4a59c1324335bceda5362')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4622.g602146d-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
