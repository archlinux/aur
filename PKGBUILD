pkgname=opencode-desktop-git-bin
pkgver=2.6.4.dev.r6071.g43e1c86
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.4.dev.r6071.g43e1c86-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.4.dev.r6071.g43e1c86/opencode-desktop-git-2.6.4.dev.r6071.g43e1c86-1-x86_64.pkg.tar.zst")
sha256sums=('61c51210f6bdb7e96ad2181d415007fe6b66424f7ee622f9877720bfa701aee1')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.4.dev.r6071.g43e1c86-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
