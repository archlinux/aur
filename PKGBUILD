pkgname=opencode-desktop-git-bin
pkgver=2.7.0.dev.r7132.gf8ee256
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.7.0.dev.r7132.gf8ee256-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.7.0.dev.r7132.gf8ee256/opencode-desktop-git-2.7.0.dev.r7132.gf8ee256-1-x86_64.pkg.tar.zst")
sha256sums=('b9a3344ec47d68778e69e99b1d8a08cc7320e1d20aec7f21f3297c131a9583ba')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.7.0.dev.r7132.gf8ee256-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
