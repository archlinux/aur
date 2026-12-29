pkgname=opencode-desktop-git-bin
pkgver=2.6.7.dev.r7130.gb437d26
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.7.dev.r7130.gb437d26-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.7.dev.r7130.gb437d26/opencode-desktop-git-2.6.7.dev.r7130.gb437d26-1-x86_64.pkg.tar.zst")
sha256sums=('b1b8b38df20fa5e01bfc967df4ce660b7f0e35e681161930b053175fa79dd499')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.7.dev.r7130.gb437d26-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
