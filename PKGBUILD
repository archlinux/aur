pkgname=opencode-desktop-git-bin
pkgver=2.6.4.dev.r5753.gc6cc0c8
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.4.dev.r5753.gc6cc0c8-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.4.dev.r5753.gc6cc0c8/opencode-desktop-git-2.6.4.dev.r5753.gc6cc0c8-1-x86_64.pkg.tar.zst")
sha256sums=('9f2b3ea9522b03c45c032461a6ee5ff7a38fbdfc5dc14e5c0813a2a4be8b6ea9')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.4.dev.r5753.gc6cc0c8-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
