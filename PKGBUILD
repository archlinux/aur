pkgname=opencode-git-bin
pkgver=2.6.7.r671.g03db849
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r671.g03db849-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r671.g03db849/opencode-git-2.6.7.r671.g03db849-1-x86_64.pkg.tar.zst")
sha256sums=('7b77fbb268fe8a587168fef9652d2b170f984bf657ec1cd6a0d9f746d5c32198')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r671.g03db849-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
