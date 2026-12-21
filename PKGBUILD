pkgname=opencode-git-bin
pkgver=2.6.6.r357.gf0a915e
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r357.gf0a915e-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r357.gf0a915e/opencode-git-2.6.6.r357.gf0a915e-1-x86_64.pkg.tar.zst")
sha256sums=('5b6043155e331ee3733a4afe5ddf53efe61dbe6d6f2dbe018891609f5fd4a449')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r357.gf0a915e-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
