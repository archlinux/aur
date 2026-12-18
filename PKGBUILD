pkgname=opencode-git-bin
pkgver=2.6.3.r237.g7448fd9
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.3.r238.g1a56f8a-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.3.r237.g7448fd9/opencode-git-2.6.3.r238.g1a56f8a-1-x86_64.pkg.tar.zst")
sha256sums=('f766fb798079dbafb3971f676ca29b714ca7679f465b66b9605619b334cca032')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.3.r238.g1a56f8a-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
