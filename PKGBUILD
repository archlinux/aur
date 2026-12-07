pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r3835.gad61441
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r3835.gad61441-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r3835.gad61441/opencode-rune-git-0.0.0.dev.r3835.gad61441-1-x86_64.pkg.tar.zst")
sha256sums=('cff6a717f4b611565a91c0bdd74a106989a1ec83ddbb64f4a7297ee61c0cd98f')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r3835.gad61441-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
