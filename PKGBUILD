pkgname=opencode-git-bin
pkgver=2.6.7.r260.g5cd0747
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r260.g5cd0747-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r260.g5cd0747/opencode-git-2.6.7.r260.g5cd0747-1-x86_64.pkg.tar.zst")
sha256sums=('f24c536c20804ff04c1f521751febcadd9ab5ec03147b815f7674bf64917b691')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r260.g5cd0747-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
