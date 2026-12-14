pkgname=opencode-git-bin
pkgver=2.5.1.r5539.g4bcb68c
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5539.g4bcb68c-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5539.g4bcb68c/opencode-git-2.5.1.r5539.g4bcb68c-1-x86_64.pkg.tar.zst")
sha256sums=('132193d806fde1c4f3513b81a4846eb1a8a8e094cc3dac9c3bbd3dd73fb0d3a5')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5539.g4bcb68c-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
