pkgname=opencode-desktop-git-bin
pkgver=2.6.7.dev.r7093.g9a16cb3
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.7.dev.r7093.g9a16cb3-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.7.dev.r7093.g9a16cb3/opencode-desktop-git-2.6.7.dev.r7093.g9a16cb3-1-x86_64.pkg.tar.zst")
sha256sums=('d7a058006ae5b111143ef6e774d52af6ca5e7605f9370c16cf796627e901ecba')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.7.dev.r7093.g9a16cb3-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
