pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r3788.g2f6d8e5
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r3788.g2f6d8e5-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r3788.g2f6d8e5/opencode-rune-git-0.0.0.dev.r3788.g2f6d8e5-1-x86_64.pkg.tar.zst")
sha256sums=('c1ad99430372b37163a169caedf59e2804a679dd65bfc481c70c96664f46f70f')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r3788.g2f6d8e5-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
