pkgname=opencode-git-bin
pkgver=2.6.7.r575.g596e727
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r575.g596e727-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r575.g596e727/opencode-git-2.6.7.r575.g596e727-1-x86_64.pkg.tar.zst")
sha256sums=('85faf1ce3b6590dc7014ea2d5ee4812a557ffafcb3f5cbc28cfa8ecc83876c19')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r575.g596e727-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
