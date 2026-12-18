pkgname=opencode-desktop-git-bin
pkgver=2.6.3.dev.r5635.g63f3c0d
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.3.dev.r5636.g7e9ae08-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.3.dev.r5635.g63f3c0d/opencode-desktop-git-2.6.3.dev.r5636.g7e9ae08-1-x86_64.pkg.tar.zst")
sha256sums=('59768da70161c1056e53684bc0134ccd49171dd4ac12b17c3171097e2fa4eb2f')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.3.dev.r5636.g7e9ae08-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
