pkgname=opencode-desktop-git-bin
pkgver=2.6.6.dev.r6683.gfc4d07c
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.6.dev.r6683.gfc4d07c-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.6.dev.r6683.gfc4d07c/opencode-desktop-git-2.6.6.dev.r6683.gfc4d07c-1-x86_64.pkg.tar.zst")
sha256sums=('5bf47681f3992f5756b585a624cba8dbdcba41fbe02c9302702846364d5f0b9a')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.6.dev.r6683.gfc4d07c-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
