pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r3827.ga4f51eb
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r3827.ga4f51eb-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r3827.ga4f51eb/opencode-rune-git-0.0.0.dev.r3827.ga4f51eb-1-x86_64.pkg.tar.zst")
sha256sums=('71824a6af0292879c1961584f490541df3ae316bee5747c26d929f542d2b8a10')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r3827.ga4f51eb-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
