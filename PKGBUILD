pkgname=opencode-git-bin
pkgver=2.7.0.r303.g02b2f38
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r303.g02b2f38-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r303.g02b2f38/opencode-git-2.7.0.r303.g02b2f38-1-x86_64.pkg.tar.zst")
sha256sums=('79b19a56d54ebcd939d8edcb5b9e243becebe410156af3629bc815da7a617592')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r303.g02b2f38-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
