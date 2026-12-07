pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r3837.g2f7ba62
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r3837.g2f7ba62-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r3837.g2f7ba62/opencode-rune-git-0.0.0.dev.r3837.g2f7ba62-1-x86_64.pkg.tar.zst")
sha256sums=('122cd07ea7d724b4dbca49fd4afde6db7e4a43030e06efa6562d7d8c9bbfb6a8')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r3837.g2f7ba62-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
