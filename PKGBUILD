pkgname=opencode-git-bin
pkgver=2.6.6.r650.g0757bd1
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r650.g0757bd1-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r650.g0757bd1/opencode-git-2.6.6.r650.g0757bd1-1-x86_64.pkg.tar.zst")
sha256sums=('08cf4318912e54ab9ef4fec134f1e1a529660b46b07d41603771f52658096346')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r650.g0757bd1-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
