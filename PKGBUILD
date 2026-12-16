pkgname=opencode-desktop-git-bin
pkgver=2.5.1.dev.r5229.ga35fd8a
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.5.1.dev.r5235.g08d8645-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.5.1.dev.r5229.ga35fd8a/opencode-desktop-git-2.5.1.dev.r5235.g08d8645-1-x86_64.pkg.tar.zst")
sha256sums=('02494b38032a1d64a6300f9942a151fea726e67387ac443bcba51bbde29e41b9')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.5.1.dev.r5235.g08d8645-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
