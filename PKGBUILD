pkgname=opencode-desktop-git-bin
pkgver=2.6.5.dev.r6122.gfa4ab7c
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.5.dev.r6122.gfa4ab7c-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.5.dev.r6122.gfa4ab7c/opencode-desktop-git-2.6.5.dev.r6122.gfa4ab7c-1-x86_64.pkg.tar.zst")
sha256sums=('1dc1748cadf242a1c022335c7145c30e327106cdeaeaa7c985d2f0fda3f5d015')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.5.dev.r6122.gfa4ab7c-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
