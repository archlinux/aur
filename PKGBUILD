pkgname=opencode-desktop-git-bin
pkgver=0.0.0.dev.r5153.ge94dbbe
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-0.0.0.dev.r5153.ge94dbbe-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-0.0.0.dev.r5153.ge94dbbe/opencode-desktop-git-0.0.0.dev.r5153.ge94dbbe-1-x86_64.pkg.tar.zst")
sha256sums=('d0261a8726b5096206572220ec09408b999bc92550ddf39f6bd51fd1410b1f10')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-0.0.0.dev.r5153.ge94dbbe-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
