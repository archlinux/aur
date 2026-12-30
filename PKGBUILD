pkgname=opencode-git-bin
pkgver=2.7.0.r113.g7445d27
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r113.g7445d27-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r113.g7445d27/opencode-git-2.7.0.r113.g7445d27-1-x86_64.pkg.tar.zst")
sha256sums=('4701bc8ab57aeff7220b1cd7bc8977df14d2606c86f2e527ff8ef647cb260920')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r113.g7445d27-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
