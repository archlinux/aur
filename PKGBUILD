pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4552.ga2d12b6
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4557.g9b93ecd-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4552.ga2d12b6/opencode-rune-git-0.0.0.dev.r4557.g9b93ecd-1-x86_64.pkg.tar.zst")
sha256sums=('75ce19300212c1a51712e7e4d68362adb3cea15dab0c6554d234b6b71e9556c5')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4557.g9b93ecd-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
