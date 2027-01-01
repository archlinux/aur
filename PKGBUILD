pkgname=opencode-git-bin
pkgver=2.7.0.r289.g13d664e
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r289.g13d664e-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r289.g13d664e/opencode-git-2.7.0.r289.g13d664e-1-x86_64.pkg.tar.zst")
sha256sums=('d1ae623bb9706792a964eb9d4c4aba708af28fcdc29d5cf3fc750bc03a54f2a7')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r289.g13d664e-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
