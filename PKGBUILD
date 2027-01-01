pkgname=opencode-desktop-git-bin
pkgver=2.7.0.dev.r7218.g192bcd8
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.7.0.dev.r7218.g192bcd8-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.7.0.dev.r7218.g192bcd8/opencode-desktop-git-2.7.0.dev.r7218.g192bcd8-1-x86_64.pkg.tar.zst")
sha256sums=('6317183cc81fb11ec48e3bc59eb73a30a937cb7379fe5106245ef3cf6208da8f')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.7.0.dev.r7218.g192bcd8-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
