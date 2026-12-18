pkgname=opencode-desktop-git-bin
pkgver=2.6.3.dev.r5498.g5fa007d
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.3.dev.r5499.g88158bc-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.3.dev.r5498.g5fa007d/opencode-desktop-git-2.6.3.dev.r5499.g88158bc-1-x86_64.pkg.tar.zst")
sha256sums=('cd65bdd2e252631ddf3273d800983b919681e809c59779879a23dbf16d550b07')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.3.dev.r5499.g88158bc-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
