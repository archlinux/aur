pkgname=opencode-git-bin
pkgver=2.7.0.r139.ge9f0c0e
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r139.ge9f0c0e-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r139.ge9f0c0e/opencode-git-2.7.0.r139.ge9f0c0e-1-x86_64.pkg.tar.zst")
sha256sums=('f059bdbbbb0c28c61fedbb44c42ed5c1c4baa8b34454be23b353385fab82757c')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r139.ge9f0c0e-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
