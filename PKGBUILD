pkgname=opencode-desktop-git-bin
pkgver=2.5.1.dev.r5220.gef4500c
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.5.1.dev.r5227.g7c8af3e-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.5.1.dev.r5220.gef4500c/opencode-desktop-git-2.5.1.dev.r5227.g7c8af3e-1-x86_64.pkg.tar.zst")
sha256sums=('0271d5157001dde3cd42fe8afd7cc14b8e563581f8b489afd97bd07e8d4d6c03')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.5.1.dev.r5227.g7c8af3e-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
