pkgname=opencode-git-bin
pkgver=2.5.1.r5698.g4110cb1
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5698.g4110cb1-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5698.g4110cb1/opencode-git-2.5.1.r5698.g4110cb1-1-x86_64.pkg.tar.zst")
sha256sums=('301e524fa38e34161548fdbd3a625720f03c89db31024d0b02b3dffbf9eaafef')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5698.g4110cb1-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
