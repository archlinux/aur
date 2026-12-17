pkgname=opencode-git-bin
pkgver=2.6.0.r19.g5265bc8
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.0.r20.gc10f61a-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.0.r19.g5265bc8/opencode-git-2.6.0.r20.gc10f61a-1-x86_64.pkg.tar.zst")
sha256sums=('3612bbd5f866615aaf3f8f758dbca79b6121de88030a2c735c75262801f8b928')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.0.r20.gc10f61a-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
