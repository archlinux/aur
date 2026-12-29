pkgname=opencode-git-bin
pkgver=2.6.7.r700.g4511351
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r700.g4511351-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r700.g4511351/opencode-git-2.6.7.r700.g4511351-1-x86_64.pkg.tar.zst")
sha256sums=('16ecc1df93ddc5e7a80f77014dde72069fea59bf4fd8b674fd2c52966d646a9f')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r700.g4511351-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
