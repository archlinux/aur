pkgname=opencode-desktop-git-bin
pkgver=2.6.6.dev.r6231.gb2f6691
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.6.dev.r6231.gb2f6691-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.6.dev.r6231.gb2f6691/opencode-desktop-git-2.6.6.dev.r6231.gb2f6691-1-x86_64.pkg.tar.zst")
sha256sums=('bea2687ab8464ba99828d36d63e5a19de590c54fd77ad2baad170f299fcf8c33')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.6.dev.r6231.gb2f6691-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
