pkgname=opencode-desktop-git-bin
pkgver=2.6.5.dev.r6114.g748a86c
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.5.dev.r6114.g748a86c-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.5.dev.r6114.g748a86c/opencode-desktop-git-2.6.5.dev.r6114.g748a86c-1-x86_64.pkg.tar.zst")
sha256sums=('540da9cde118bcfb801fb70ac14cfcfa954a1a0ddd96b31b24afa7f7752867e0')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.5.dev.r6114.g748a86c-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
