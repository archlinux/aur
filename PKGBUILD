pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4702.ge45ae6d
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4702.ge45ae6d-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4702.ge45ae6d/opencode-rune-git-0.0.0.dev.r4702.ge45ae6d-1-x86_64.pkg.tar.zst")
sha256sums=('cbdeb85d702888a10f468a55b80ba9abe854654a08fdd1559d1c507841a2d524')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4702.ge45ae6d-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
