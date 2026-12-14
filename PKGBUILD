pkgname=opencode-desktop-git-bin
pkgver=0.0.0.dev.r5010.gf4cdaa6
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-0.0.0.dev.r5013.gc87e665-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-0.0.0.dev.r5010.gf4cdaa6/opencode-desktop-git-0.0.0.dev.r5013.gc87e665-1-x86_64.pkg.tar.zst")
sha256sums=('44726420e89ecc258ea049fc228bf847b3b84d7cca0fdaa23774eae6814bbc5a')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-0.0.0.dev.r5013.gc87e665-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
