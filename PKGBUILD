pkgname=opencode-git-bin
pkgver=2.5.1.r5971.ge349725
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5971.ge349725-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5971.ge349725/opencode-git-2.5.1.r5971.ge349725-1-x86_64.pkg.tar.zst")
sha256sums=('d77ed297db2994e60ce175d10f6549a58dd1cabfad4e1dd7adc0a479c054779b')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5971.ge349725-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
