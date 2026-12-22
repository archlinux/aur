pkgname=opencode-desktop-git-bin
pkgver=2.6.6.dev.r6747.ge61541a
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.6.dev.r6747.ge61541a-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.6.dev.r6747.ge61541a/opencode-desktop-git-2.6.6.dev.r6747.ge61541a-1-x86_64.pkg.tar.zst")
sha256sums=('3a759c6a3488154673c0d013be70b1742e25a43c73326824af5f32419da91af9')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.6.dev.r6747.ge61541a-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
