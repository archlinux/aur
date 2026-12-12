pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4827.g8d400a7
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4827.g8d400a7-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4827.g8d400a7/opencode-rune-git-0.0.0.dev.r4827.g8d400a7-1-x86_64.pkg.tar.zst")
sha256sums=('2b3cdb96aa90723632a2b078774b0be839d5f1a20cf79e18a05c9f25cd28cefd')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4827.g8d400a7-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
