pkgname=opencode-desktop-git-bin
pkgver=2.7.0.dev.r7244.g7cb631b
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.7.0.dev.r7244.g7cb631b-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.7.0.dev.r7244.g7cb631b/opencode-desktop-git-2.7.0.dev.r7244.g7cb631b-1-x86_64.pkg.tar.zst")
sha256sums=('20a229670e2644e0dac0c8051a6d57e45c3137e02068a4d78e4325cfb5e4c54a')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.7.0.dev.r7244.g7cb631b-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
