pkgname=opencode-desktop-git-bin
pkgver=2.5.1.dev.r5208.gbbee181
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.5.1.dev.r5209.g41eec22-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.5.1.dev.r5208.gbbee181/opencode-desktop-git-2.5.1.dev.r5209.g41eec22-1-x86_64.pkg.tar.zst")
sha256sums=('cd533a6d6d372a06764c87a3721fd0d5ab097b9d9a88822e40b6df247e68d023')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.5.1.dev.r5209.g41eec22-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
