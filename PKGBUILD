pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4735.gb1e5ef6
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4735.gb1e5ef6-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4735.gb1e5ef6/opencode-rune-git-0.0.0.dev.r4735.gb1e5ef6-1-x86_64.pkg.tar.zst")
sha256sums=('73699c6e738e40d9c251a731531d27453871a52cad6b5d9414ff3b09056cc435')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4735.gb1e5ef6-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
