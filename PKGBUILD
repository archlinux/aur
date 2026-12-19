pkgname=opencode-desktop-git-bin
pkgver=2.6.4.dev.r6079.g72d4a09
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.4.dev.r6079.g72d4a09-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.4.dev.r6079.g72d4a09/opencode-desktop-git-2.6.4.dev.r6079.g72d4a09-1-x86_64.pkg.tar.zst")
sha256sums=('5b27604e64adc248f100ea7eea2de8e02fb985ed01c9e9db14f955664908e5e9')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.4.dev.r6079.g72d4a09-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
