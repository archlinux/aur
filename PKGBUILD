pkgname=opencode-desktop-git-bin
pkgver=2.7.0.dev.r7150.g32db84e
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.7.0.dev.r7150.g32db84e-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.7.0.dev.r7150.g32db84e/opencode-desktop-git-2.7.0.dev.r7150.g32db84e-1-x86_64.pkg.tar.zst")
sha256sums=('663b12b489b2169fae0af686ba2703c26af27c1c5c0fe1f93e059c6e11a50e81')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.7.0.dev.r7150.g32db84e-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
