pkgname=opencode-desktop-git-bin
pkgver=2.6.6.dev.r6342.gae22059
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.6.dev.r6342.gae22059-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.6.dev.r6342.gae22059/opencode-desktop-git-2.6.6.dev.r6342.gae22059-1-x86_64.pkg.tar.zst")
sha256sums=('10ea226f8e8cc799b0aa7d64056b182d39b81c358e8f02afff11a733038c6e47')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.6.dev.r6342.gae22059-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
