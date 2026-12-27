pkgname=opencode-desktop-git-bin
pkgver=2.6.7.dev.r7072.gbdb3564
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.7.dev.r7072.gbdb3564-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.7.dev.r7072.gbdb3564/opencode-desktop-git-2.6.7.dev.r7072.gbdb3564-1-x86_64.pkg.tar.zst")
sha256sums=('dfdd69b71703140cb0da0961d83048799dce5c839b08b0a4e7736f13f07e97c8')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.7.dev.r7072.gbdb3564-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
