pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r3903.g3dafb8b
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r3903.g3dafb8b-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r3903.g3dafb8b/opencode-rune-git-0.0.0.dev.r3903.g3dafb8b-1-x86_64.pkg.tar.zst")
sha256sums=('05cfa03ddfef170af7461d4e9271ad247fa6f1d1f0302b3e9e3ad6b9547bbec2')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r3903.g3dafb8b-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
