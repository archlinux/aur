pkgname=opencode-desktop-git-bin
pkgver=0.0.0.dev.r4959.g7f54fd8
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-0.0.0.dev.r4959.g7f54fd8-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-0.0.0.dev.r4959.g7f54fd8/opencode-desktop-git-0.0.0.dev.r4959.g7f54fd8-1-x86_64.pkg.tar.zst")
sha256sums=('962e293bfcc9ab148793953f29c35e962e10ec5e4288d494849d347665f5e934')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-0.0.0.dev.r4959.g7f54fd8-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
