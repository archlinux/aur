pkgname=opencode-git-bin
pkgver=2.6.7.r586.g67ce63e
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r586.g67ce63e-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r586.g67ce63e/opencode-git-2.6.7.r586.g67ce63e-1-x86_64.pkg.tar.zst")
sha256sums=('1afac041242e85a54ff05a158dcb7538af7f873f558c1e2a1237da2283514b65')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r586.g67ce63e-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
