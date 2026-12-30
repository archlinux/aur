pkgname=opencode-git-bin
pkgver=2.7.0.r102.g8bbf65c
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r102.g8bbf65c-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r102.g8bbf65c/opencode-git-2.7.0.r102.g8bbf65c-1-x86_64.pkg.tar.zst")
sha256sums=('1878310cf833aa44731768aa7bb2b6c8b867b9364c29693090a7698191d982e0')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r102.g8bbf65c-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
