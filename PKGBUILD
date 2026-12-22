pkgname=opencode-desktop-git-bin
pkgver=2.6.7.dev.r6974.g7253f77
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.7.dev.r6974.g7253f77-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.7.dev.r6974.g7253f77/opencode-desktop-git-2.6.7.dev.r6974.g7253f77-1-x86_64.pkg.tar.zst")
sha256sums=('8e0d32d73c65015dcb600ee461b6f3415a0c30fa063f0a98891a55975879954f')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.7.dev.r6974.g7253f77-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
