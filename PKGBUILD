pkgname=opencode-desktop-git-bin
pkgver=2.6.3.dev.r5661.gbbf45eb
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.3.dev.r5661.gbbf45eb-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.3.dev.r5661.gbbf45eb/opencode-desktop-git-2.6.3.dev.r5661.gbbf45eb-1-x86_64.pkg.tar.zst")
sha256sums=('85045fb07136217e77087699d67ef649e94135702422001f5774cc4afcef57b4')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.3.dev.r5661.gbbf45eb-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
