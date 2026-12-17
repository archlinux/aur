pkgname=opencode-desktop-git-bin
pkgver=2.6.3.dev.r5476.g7632940
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.3.dev.r5481.g7d591ca-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.3.dev.r5476.g7632940/opencode-desktop-git-2.6.3.dev.r5481.g7d591ca-1-x86_64.pkg.tar.zst")
sha256sums=('2a78b0695bcad39cca1b66624f2cf0adb51ac70fdc3b069f1b84929aa6202b1d')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.3.dev.r5481.g7d591ca-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
