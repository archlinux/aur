pkgname=opencode-desktop-git-bin
pkgver=2.5.1.dev.r5303.g7895e1d
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.5.1.dev.r5303.g7895e1d-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.5.1.dev.r5303.g7895e1d/opencode-desktop-git-2.5.1.dev.r5303.g7895e1d-1-x86_64.pkg.tar.zst")
sha256sums=('b58f07e7248fabebf59ab19ba53476438cab5e19cb477a2daa0ef47f87297a1d')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.5.1.dev.r5303.g7895e1d-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
