pkgname=opencode-desktop-git-bin
pkgver=2.6.5.dev.r6121.ge3c6ceb
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.5.dev.r6121.ge3c6ceb-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.5.dev.r6121.ge3c6ceb/opencode-desktop-git-2.6.5.dev.r6121.ge3c6ceb-1-x86_64.pkg.tar.zst")
sha256sums=('cf8a53a5cafd14ecde40b55899cf12d3ceccf805b045f37a75d69a9ea49fd4db')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.5.dev.r6121.ge3c6ceb-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
