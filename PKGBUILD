pkgname=opencode-git-bin
pkgver=2.7.0.r286.g3d07215
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r286.g3d07215-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r286.g3d07215/opencode-git-2.7.0.r286.g3d07215-1-x86_64.pkg.tar.zst")
sha256sums=('56591f0a56c57ab4710c24061e00ed6196fd93d642320f60c7192a44d3c2eb4f')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r286.g3d07215-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
