pkgname=opencode-desktop-git-bin
pkgver=2.6.6.dev.r6440.gb337d11
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.6.dev.r6440.gb337d11-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.6.dev.r6440.gb337d11/opencode-desktop-git-2.6.6.dev.r6440.gb337d11-1-x86_64.pkg.tar.zst")
sha256sums=('3d12392a4094a74db5d6e27a92b0309b38f317f2c122bfade48feb0977bbdf9b')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.6.dev.r6440.gb337d11-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
