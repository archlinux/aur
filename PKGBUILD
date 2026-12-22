pkgname=opencode-desktop-git-bin
pkgver=2.6.7.dev.r6941.gb580474
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.7.dev.r6941.gb580474-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.7.dev.r6941.gb580474/opencode-desktop-git-2.6.7.dev.r6941.gb580474-1-x86_64.pkg.tar.zst")
sha256sums=('de4aa1eadbfd3a22cbb962dc5395cdfb64311ae2c7310cd9975ced3099fa0cdd')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.7.dev.r6941.gb580474-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
