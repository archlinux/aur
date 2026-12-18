pkgname=opencode-desktop-git-bin
pkgver=2.6.3.dev.r5657.g43d79d5
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.3.dev.r5657.g43d79d5-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.3.dev.r5657.g43d79d5/opencode-desktop-git-2.6.3.dev.r5657.g43d79d5-1-x86_64.pkg.tar.zst")
sha256sums=('e672ff222bd73583dc93945c144cbdbe9a5ab65c9832d5a6ce617e06aff70bd1')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.3.dev.r5657.g43d79d5-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
