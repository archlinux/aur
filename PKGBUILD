pkgname=opencode-desktop-git-bin
pkgver=2.6.4.dev.r6057.g6b4b874
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.4.dev.r6057.g6b4b874-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.4.dev.r6057.g6b4b874/opencode-desktop-git-2.6.4.dev.r6057.g6b4b874-1-x86_64.pkg.tar.zst")
sha256sums=('ae3dcf56c0ba04bb0add44cabb01a42a0cf4095f7159a27579352a57c8d33f13')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.4.dev.r6057.g6b4b874-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
