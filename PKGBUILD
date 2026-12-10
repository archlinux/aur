pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4179.gc23d8b4
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4180.gfabecd5-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4179.gc23d8b4/opencode-rune-git-0.0.0.dev.r4180.gfabecd5-1-x86_64.pkg.tar.zst")
sha256sums=('12c08ff2be1e11b5d19c831053a01f66bc3bc304f453708f52c72edfd4ec8d61')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4180.gfabecd5-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
