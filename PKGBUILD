pkgname=opencode-desktop-git-bin
pkgver=2.6.4.dev.r6062.g1c7bb7f
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.4.dev.r6062.g1c7bb7f-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.4.dev.r6062.g1c7bb7f/opencode-desktop-git-2.6.4.dev.r6062.g1c7bb7f-1-x86_64.pkg.tar.zst")
sha256sums=('6af78a078315018c1db1bd288d78d6c7f5b6619cbac69e1f4136a7592683054b')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.4.dev.r6062.g1c7bb7f-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
