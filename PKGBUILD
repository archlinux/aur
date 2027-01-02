pkgname=opencode-desktop-git-bin
pkgver=2.7.0.dev.r7249.ga9774d9
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.7.0.dev.r7249.ga9774d9-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.7.0.dev.r7249.ga9774d9/opencode-desktop-git-2.7.0.dev.r7249.ga9774d9-1-x86_64.pkg.tar.zst")
sha256sums=('5f325cb39971df813a271d63777b4850501209a10d98922549c2b491c427046f')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.7.0.dev.r7249.ga9774d9-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
