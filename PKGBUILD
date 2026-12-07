pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r3819.gf52088d
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r3819.gf52088d-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r3819.gf52088d/opencode-rune-git-0.0.0.dev.r3819.gf52088d-1-x86_64.pkg.tar.zst")
sha256sums=('a32e7b2f80635732b59109ddb4ffb87ff9926f1bf2ce21ad87ce18699d31be48')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r3819.gf52088d-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
