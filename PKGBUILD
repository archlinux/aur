pkgname=opencode-desktop-git-bin
pkgver=2.6.7.dev.r7125.g83aea18
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.7.dev.r7125.g83aea18-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.7.dev.r7125.g83aea18/opencode-desktop-git-2.6.7.dev.r7125.g83aea18-1-x86_64.pkg.tar.zst")
sha256sums=('9367da0ffa0e1cf9bc7beb42c6b79e39051bf2c0d3114231efe8583a2da305d5')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.7.dev.r7125.g83aea18-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
