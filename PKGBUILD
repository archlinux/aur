pkgname=opencode-git-bin
pkgver=2.6.6.r111.g4d476ea
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r111.g4d476ea-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r111.g4d476ea/opencode-git-2.6.6.r111.g4d476ea-1-x86_64.pkg.tar.zst")
sha256sums=('7af959c059bdb2cb67f51d8870cda19f4990d9a0529f7e2df140ed2e5c2997f9')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r111.g4d476ea-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
