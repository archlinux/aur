pkgname=opencode-desktop-git-bin
pkgver=2.6.6.dev.r6256.gfcc7f9a
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.6.dev.r6256.gfcc7f9a-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.6.dev.r6256.gfcc7f9a/opencode-desktop-git-2.6.6.dev.r6256.gfcc7f9a-1-x86_64.pkg.tar.zst")
sha256sums=('b58aac0cd98f3768e04ca28c31b69afa159c68fd85301e6620e213dd1d474958')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.6.dev.r6256.gfcc7f9a-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
