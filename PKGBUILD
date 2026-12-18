pkgname=opencode-desktop-git-bin
pkgver=2.6.4.dev.r5752.g26d1a7e
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.4.dev.r5752.g26d1a7e-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.4.dev.r5752.g26d1a7e/opencode-desktop-git-2.6.4.dev.r5752.g26d1a7e-1-x86_64.pkg.tar.zst")
sha256sums=('b8cee2b863da69355f42e725e2f9d7370242cc414e2f019cc47dff0701445b37')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.4.dev.r5752.g26d1a7e-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
