pkgname=opencode-desktop-git-bin
pkgver=2.6.4.dev.r5876.gd1772ec
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.4.dev.r5876.gd1772ec-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.4.dev.r5876.gd1772ec/opencode-desktop-git-2.6.4.dev.r5876.gd1772ec-1-x86_64.pkg.tar.zst")
sha256sums=('2758a57b6a82f297ddf1afd38b8ab4bae3e873ff37d1879c3e54477d0a395226')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.4.dev.r5876.gd1772ec-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
