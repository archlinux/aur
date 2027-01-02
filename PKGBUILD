pkgname=opencode-git-bin
pkgver=2.7.0.r394.ga367c4b
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r394.ga367c4b-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r394.ga367c4b/opencode-git-2.7.0.r394.ga367c4b-1-x86_64.pkg.tar.zst")
sha256sums=('44d9156a54ef361c788dd076b954c82f7bcbe56cd81bf89981093e27dcf10eff')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r394.ga367c4b-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
