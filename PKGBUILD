pkgname=opencode-git-bin
pkgver=2.6.6.r119.g78ccecd
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r119.g78ccecd-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r119.g78ccecd/opencode-git-2.6.6.r119.g78ccecd-1-x86_64.pkg.tar.zst")
sha256sums=('647bd87ab8cb66f4933e6f0a9eb49722da76869f02c0d7b3865820cd7d27a371')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r119.g78ccecd-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
