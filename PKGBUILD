pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4886.g7a531f0
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4887.ga708641-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4886.g7a531f0/opencode-rune-git-0.0.0.dev.r4887.ga708641-1-x86_64.pkg.tar.zst")
sha256sums=('e7a5d976c16c39b4b40ee1f9f5c822dee28f45fc9d36bfd73ee84a1778f0d52a')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4887.ga708641-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
