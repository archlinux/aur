pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r3855.gd72aa8f
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r3856.gc0f8d1c-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r3855.gd72aa8f/opencode-rune-git-0.0.0.dev.r3856.gc0f8d1c-1-x86_64.pkg.tar.zst")
sha256sums=('3405ab02c1af24fd05fb779cb31cff413a7695e7e70b9d321c993665eb721a1c')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r3856.gc0f8d1c-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
