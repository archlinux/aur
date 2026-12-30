pkgname=opencode-git-bin
pkgver=2.7.0.r73.gd950658
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r73.gd950658-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r73.gd950658/opencode-git-2.7.0.r73.gd950658-1-x86_64.pkg.tar.zst")
sha256sums=('d5a9522fbe75599a5533a79e2bf7579a2d4883be8ee7a0442a81df45015c2def')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r73.gd950658-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
