pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4692.geb86c27
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4692.geb86c27-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4692.geb86c27/opencode-rune-git-0.0.0.dev.r4692.geb86c27-1-x86_64.pkg.tar.zst")
sha256sums=('0aba992dec7e5b4000b8bed50cb31ef3738a3ad615337828b697d961a119f322')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4692.geb86c27-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
