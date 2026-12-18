pkgname=opencode-git-bin
pkgver=2.6.3.r245.gad95416
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.3.r245.gad95416-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.3.r245.gad95416/opencode-git-2.6.3.r245.gad95416-1-x86_64.pkg.tar.zst")
sha256sums=('800cd56fbbfdd6de6f5c2e42d8f4adebed27609b84932644c5ea028a840c1f12')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.3.r245.gad95416-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
