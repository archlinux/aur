pkgname=opencode-git-bin
pkgver=2.6.4.r178.ge54352c
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.4.r178.ge54352c-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.4.r178.ge54352c/opencode-git-2.6.4.r178.ge54352c-1-x86_64.pkg.tar.zst")
sha256sums=('e42479b71499fe2f54e31b22fe90e2cefbceb90ba2b0691edd8cc63c573835dc')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.4.r178.ge54352c-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
