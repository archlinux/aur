pkgname=opencode-desktop-git-bin
pkgver=2.6.6.dev.r6803.gd14b832
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.6.dev.r6803.gd14b832-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.6.dev.r6803.gd14b832/opencode-desktop-git-2.6.6.dev.r6803.gd14b832-1-x86_64.pkg.tar.zst")
sha256sums=('bea5eedd0f2589f75f036bc7aeca0aac3bca61067a918aed23361f05f416c58f')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.6.dev.r6803.gd14b832-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
