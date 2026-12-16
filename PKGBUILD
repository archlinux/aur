pkgname=opencode-desktop-git-bin
pkgver=2.5.1.dev.r5309.g3b5fea5
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.5.1.dev.r5309.g3b5fea5-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.5.1.dev.r5309.g3b5fea5/opencode-desktop-git-2.5.1.dev.r5309.g3b5fea5-1-x86_64.pkg.tar.zst")
sha256sums=('5bd71f80e6893b68c900f3fcc88535e7b7b9d6a046c2216021d236bd5581d0e9')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.5.1.dev.r5309.g3b5fea5-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
