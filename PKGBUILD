pkgname=opencode-git-bin
pkgver=2.6.6.r640.ge61541a
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r640.ge61541a-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r640.ge61541a/opencode-git-2.6.6.r640.ge61541a-1-x86_64.pkg.tar.zst")
sha256sums=('1f090cfa055e9170e15f247423143583e87c61b41aaf4535cd9e85243d099652')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r640.ge61541a-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
