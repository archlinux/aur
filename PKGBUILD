pkgname=opencode-git-bin
pkgver=2.6.6.r396.g253aef1
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r396.g253aef1-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r396.g253aef1/opencode-git-2.6.6.r396.g253aef1-1-x86_64.pkg.tar.zst")
sha256sums=('d353d5e43e65dd64a8ca2e84027db7a78b7f1d0605cbaff9ff0fed21a9db93a8')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r396.g253aef1-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
