pkgname=opencode-desktop-git-bin
pkgver=0.0.0.dev.r4978.gf9340d3
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-0.0.0.dev.r4979.gf0da088-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-0.0.0.dev.r4978.gf9340d3/opencode-desktop-git-0.0.0.dev.r4979.gf0da088-1-x86_64.pkg.tar.zst")
sha256sums=('bad253fc27c3f6f222d7064a6eb05861f7d70e274400d54ca4732d5a6a96cd6f')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-0.0.0.dev.r4979.gf0da088-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
