pkgname=opencode-git-bin
pkgver=2.7.0.r217.ga90d712
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r217.ga90d712-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r217.ga90d712/opencode-git-2.7.0.r217.ga90d712-1-x86_64.pkg.tar.zst")
sha256sums=('977801b0117bb48baea56035f9a0d8bd155f6004e545e550a500646ffd5720a3')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r217.ga90d712-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
