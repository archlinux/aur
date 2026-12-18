pkgname=opencode-desktop-git-bin
pkgver=2.6.4.dev.r5722.gb878150
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.4.dev.r5722.gb878150-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.4.dev.r5722.gb878150/opencode-desktop-git-2.6.4.dev.r5722.gb878150-1-x86_64.pkg.tar.zst")
sha256sums=('12eb8ef404e88b8d3d7562875f3f3792cd098065680dee01f3900634733b2968')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.4.dev.r5722.gb878150-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
