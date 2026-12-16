pkgname=opencode-git-bin
pkgver=2.5.1.r5796.g4965c7c
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5796.g4965c7c-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5796.g4965c7c/opencode-git-2.5.1.r5796.g4965c7c-1-x86_64.pkg.tar.zst")
sha256sums=('102bd91604535e71e336004e3ad7399908c5aaa5cc53408cbf6bfb54c70d4118')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5796.g4965c7c-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
