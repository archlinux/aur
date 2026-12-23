pkgname=opencode-desktop-git-bin
pkgver=2.6.7.dev.r7004.g3a4eb9a
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.7.dev.r7004.g3a4eb9a-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.7.dev.r7004.g3a4eb9a/opencode-desktop-git-2.6.7.dev.r7004.g3a4eb9a-1-x86_64.pkg.tar.zst")
sha256sums=('3694a39ea494140c5c11cccc3b142c93fda74a8f29ebefb48f757b14f409ca05')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.7.dev.r7004.g3a4eb9a-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
