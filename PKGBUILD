pkgname=opencode-desktop-git-bin
pkgver=2.5.1.dev.r5170.gaedd445
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.5.1.dev.r5171.g79fb30c-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.5.1.dev.r5170.gaedd445/opencode-desktop-git-2.5.1.dev.r5171.g79fb30c-1-x86_64.pkg.tar.zst")
sha256sums=('8211a409fa31bf87c8153f725879d8c902c767ee7a98319be772c8c39dfee97a')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.5.1.dev.r5171.g79fb30c-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
