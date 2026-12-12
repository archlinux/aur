pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4745.gbaa090b
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4745.gbaa090b-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4745.gbaa090b/opencode-rune-git-0.0.0.dev.r4745.gbaa090b-1-x86_64.pkg.tar.zst")
sha256sums=('c5ac3a4fd067db9ba303c3bc330c0fde238e1606906aa984f0016941e73976b7')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4745.gbaa090b-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
