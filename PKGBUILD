pkgname=opencode-git-bin
pkgver=2.6.7.r30.g19515c7
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r30.g19515c7-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r30.g19515c7/opencode-git-2.6.7.r30.g19515c7-1-x86_64.pkg.tar.zst")
sha256sums=('fb9fb9b1269c7ad7c80aa8884690d86b15efbde227a920d11f875bc544d90645')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r30.g19515c7-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
