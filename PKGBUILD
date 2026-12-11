pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4597.g556eb85
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4599.ge28099e-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4597.g556eb85/opencode-rune-git-0.0.0.dev.r4599.ge28099e-1-x86_64.pkg.tar.zst")
sha256sums=('281373161b099a1b74b203fe7dc0aeb357f08dca7fc816fb64021115ed3e81d1')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4599.ge28099e-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
