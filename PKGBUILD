pkgname=opencode-desktop-git-bin
pkgver=2.5.1.dev.r5196.g1aa659b
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.5.1.dev.r5196.g1aa659b-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.5.1.dev.r5196.g1aa659b/opencode-desktop-git-2.5.1.dev.r5196.g1aa659b-1-x86_64.pkg.tar.zst")
sha256sums=('9a2e0b1894a1e747ce9c87ecdfae861baea21ee53b08d74c1a9e428a87afd1ab')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.5.1.dev.r5196.g1aa659b-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
