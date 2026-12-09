pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4025.gcb905e0
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4026.g7f6cac7-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4025.gcb905e0/opencode-rune-git-0.0.0.dev.r4026.g7f6cac7-1-x86_64.pkg.tar.zst")
sha256sums=('53025f1bb52a3a258018adade501e63b05c9a06121cb979e9d693e26f45c4fb2')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4026.g7f6cac7-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
