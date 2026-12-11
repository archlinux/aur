pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4677.g8a96b61
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4678.g25e9a88-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4677.g8a96b61/opencode-rune-git-0.0.0.dev.r4678.g25e9a88-1-x86_64.pkg.tar.zst")
sha256sums=('cba897168e5409d12d15913de597be9d7eb23cdcf6563c6aebb7dfac2989f0ef')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4678.g25e9a88-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
