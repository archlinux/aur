pkgname=opencode-desktop-git-bin
pkgver=2.6.6.dev.r6789.gbde9118
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.6.dev.r6789.gbde9118-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.6.dev.r6789.gbde9118/opencode-desktop-git-2.6.6.dev.r6789.gbde9118-1-x86_64.pkg.tar.zst")
sha256sums=('1e914d9d3d8ea739c62f26e7fa945288bf10d5ba7e7c6787e639b735dabaa324')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.6.dev.r6789.gbde9118-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
