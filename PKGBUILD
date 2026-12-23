pkgname=opencode-git-bin
pkgver=2.6.7.r305.g3a4eb9a
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r305.g3a4eb9a-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r305.g3a4eb9a/opencode-git-2.6.7.r305.g3a4eb9a-1-x86_64.pkg.tar.zst")
sha256sums=('ae89fae596fa1912ed6ecb95bb8666a54bfa726cce08866a817ce5e19c4ad392')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r305.g3a4eb9a-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
