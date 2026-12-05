pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r3732.g296ac38
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r3732.g296ac38-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r3732.g296ac38/opencode-rune-git-0.0.0.dev.r3732.g296ac38-1-x86_64.pkg.tar.zst")
sha256sums=('8f6e9bd31892299f867392a5faa7143c1f8b865a548e38f7a4799d0d30b8f9ce')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r3732.g296ac38-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
