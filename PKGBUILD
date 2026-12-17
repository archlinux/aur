pkgname=opencode-desktop-git-bin
pkgver=2.6.0.dev.r5411.g853d4fe
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.0.dev.r5411.g853d4fe-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.0.dev.r5411.g853d4fe/opencode-desktop-git-2.6.0.dev.r5411.g853d4fe-1-x86_64.pkg.tar.zst")
sha256sums=('7508a3d5e29e6ce05798ef900038560c6db6aee5dc12977759f2fef118e19d3c')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.0.dev.r5411.g853d4fe-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
