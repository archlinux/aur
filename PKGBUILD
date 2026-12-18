pkgname=opencode-desktop-git-bin
pkgver=2.6.4.dev.r5896.g5745d53
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.4.dev.r5896.g5745d53-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.4.dev.r5896.g5745d53/opencode-desktop-git-2.6.4.dev.r5896.g5745d53-1-x86_64.pkg.tar.zst")
sha256sums=('d1282a8cef88725303257fd88e767c129efa795c0f64e9ce19d2955591dd4e7f')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.4.dev.r5896.g5745d53-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
