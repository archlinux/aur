pkgname=opencode-git-bin
pkgver=2.6.4.r150.g81b2cd5
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.4.r150.g81b2cd5-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.4.r150.g81b2cd5/opencode-git-2.6.4.r150.g81b2cd5-1-x86_64.pkg.tar.zst")
sha256sums=('cdba795fc73f7e2285597cc1023a00b2da424f3a1163ff3d64c3ffa8c0ca1dd7')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.4.r150.g81b2cd5-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
