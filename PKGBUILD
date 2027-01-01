pkgname=opencode-git-bin
pkgver=2.7.0.r272.g1ef0f63
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r272.g1ef0f63-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r272.g1ef0f63/opencode-git-2.7.0.r272.g1ef0f63-1-x86_64.pkg.tar.zst")
sha256sums=('ec09e844610fcd3934fcdabc232307beb5b66bf87ccc313578287cf881f1f700')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r272.g1ef0f63-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
