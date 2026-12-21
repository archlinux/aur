pkgname=opencode-desktop-git-bin
pkgver=2.6.6.dev.r6533.g253aef1
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.6.dev.r6533.g253aef1-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.6.dev.r6533.g253aef1/opencode-desktop-git-2.6.6.dev.r6533.g253aef1-1-x86_64.pkg.tar.zst")
sha256sums=('49170021ae6633b7bca137071bd9df86bc68ba658167448f6025bbae3e105d58')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.6.dev.r6533.g253aef1-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
