pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4012.gdcbafc5
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4012.gdcbafc5-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4012.gdcbafc5/opencode-rune-git-0.0.0.dev.r4012.gdcbafc5-1-x86_64.pkg.tar.zst")
sha256sums=('e6dfd6e4b663d1bda61756beb3d89cbb0f2ebd865c60a2884f9682518c5ee71d')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4012.gdcbafc5-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
