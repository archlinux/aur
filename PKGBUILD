pkgname=opencode-desktop-git-bin
pkgver=2.7.0.dev.r7163.gdc44f92
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.7.0.dev.r7163.gdc44f92-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.7.0.dev.r7163.gdc44f92/opencode-desktop-git-2.7.0.dev.r7163.gdc44f92-1-x86_64.pkg.tar.zst")
sha256sums=('58d30391768f24698863df44d8071abe4d0cf1aa67782f558b393c67aa749ddd')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.7.0.dev.r7163.gdc44f92-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
