pkgname=opencode-desktop-git-bin
pkgver=2.7.0.dev.r7190.ga3e3b9a
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.7.0.dev.r7190.ga3e3b9a-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.7.0.dev.r7190.ga3e3b9a/opencode-desktop-git-2.7.0.dev.r7190.ga3e3b9a-1-x86_64.pkg.tar.zst")
sha256sums=('14d0a7d7687b8c1d4707f71047b60d581ff6f6da176639bd3a6e70c90e1c8041')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.7.0.dev.r7190.ga3e3b9a-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
