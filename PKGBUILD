pkgname=opencode-git-bin
pkgver=2.6.7.r532.gaa53a6c
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r532.gaa53a6c-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r532.gaa53a6c/opencode-git-2.6.7.r532.gaa53a6c-1-x86_64.pkg.tar.zst")
sha256sums=('e465edf50156b72d1582cbc5cf15504b8f66796c9a50f7e80cbfddec96321db4')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r532.gaa53a6c-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
