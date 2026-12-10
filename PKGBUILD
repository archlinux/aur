pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4239.g9ae4737
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4241.gc9d60b7-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4239.g9ae4737/opencode-rune-git-0.0.0.dev.r4241.gc9d60b7-1-x86_64.pkg.tar.zst")
sha256sums=('ca17965b1298ae1dac90d3a66e6755bbc6a5a10d684513d41abbdfced6eaa077')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4241.gc9d60b7-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
