pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r3991.g93a6941
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r3991.g93a6941-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r3991.g93a6941/opencode-rune-git-0.0.0.dev.r3991.g93a6941-1-x86_64.pkg.tar.zst")
sha256sums=('cf614062ef2b8ef68cc3255a35af122495962b4c0f0f5646e923585fce4f800d')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r3991.g93a6941-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
