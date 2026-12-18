pkgname=opencode-git-bin
pkgver=2.6.4.r49.g4b74ebc
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.4.r49.g4b74ebc-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.4.r49.g4b74ebc/opencode-git-2.6.4.r49.g4b74ebc-1-x86_64.pkg.tar.zst")
sha256sums=('48048c2ecff4ba49e6ba1497c5ea1fc2dafa057b77323e49de89b20f434d1f45')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.4.r49.g4b74ebc-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
