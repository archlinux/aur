pkgname=opencode-desktop-git-bin
pkgver=2.6.4.dev.r5779.g8d99f1c
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.4.dev.r5779.g8d99f1c-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.4.dev.r5779.g8d99f1c/opencode-desktop-git-2.6.4.dev.r5779.g8d99f1c-1-x86_64.pkg.tar.zst")
sha256sums=('624d2e8b82ea282215f2fcda1481cfa931bde1d32a62f977683663757ec73580')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.4.dev.r5779.g8d99f1c-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
