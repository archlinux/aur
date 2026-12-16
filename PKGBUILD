pkgname=opencode-desktop-git-bin
pkgver=2.5.1.dev.r5310.g1e3c95a
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.5.1.dev.r5311.gdb8904b-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.5.1.dev.r5310.g1e3c95a/opencode-desktop-git-2.5.1.dev.r5311.gdb8904b-1-x86_64.pkg.tar.zst")
sha256sums=('d59c0ff590a797b664009504a5708bf9469e79b811abc58649864596b3b54a36')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.5.1.dev.r5311.gdb8904b-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
