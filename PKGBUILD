pkgname=opencode-desktop-git-bin
pkgver=2.6.4.dev.r5769.g6d36f0a
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.4.dev.r5769.g6d36f0a-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.4.dev.r5769.g6d36f0a/opencode-desktop-git-2.6.4.dev.r5769.g6d36f0a-1-x86_64.pkg.tar.zst")
sha256sums=('f67249a460dbf490f12655b7163f51eaf84b61890cd8ccb44616c009a0deb0db')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.4.dev.r5769.g6d36f0a-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
