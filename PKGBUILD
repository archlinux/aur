pkgname=opencode-desktop-git-bin
pkgver=0.0.0.dev.r5027.gc4e4f47
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-0.0.0.dev.r5028.g17c865e-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-0.0.0.dev.r5027.gc4e4f47/opencode-desktop-git-0.0.0.dev.r5028.g17c865e-1-x86_64.pkg.tar.zst")
sha256sums=('129e6341bbe32830e95271b96c4e076f110fe55aa799b06029c06febf88c3503')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-0.0.0.dev.r5028.g17c865e-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
