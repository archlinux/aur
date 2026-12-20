pkgname=opencode-git-bin
pkgver=2.6.6.r69.g556b517
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r69.g556b517-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r69.g556b517/opencode-git-2.6.6.r69.g556b517-1-x86_64.pkg.tar.zst")
sha256sums=('c89e82acb5d12fca58d6c547883f32f13c64bbbe5d13d7bb80aa76e097fd855d')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r69.g556b517-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
