pkgname=opencode-desktop-git-bin
pkgver=2.7.0.dev.r7172.g8bbf65c
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.7.0.dev.r7172.g8bbf65c-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.7.0.dev.r7172.g8bbf65c/opencode-desktop-git-2.7.0.dev.r7172.g8bbf65c-1-x86_64.pkg.tar.zst")
sha256sums=('7314415b8ca4904053e3cf977ac0614b358dba954eb6e7e6f95932bd6c54236a')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.7.0.dev.r7172.g8bbf65c-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
