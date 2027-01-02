pkgname=opencode-git-bin
pkgver=2.7.0.r322.g6875037
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r322.g6875037-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r322.g6875037/opencode-git-2.7.0.r322.g6875037-1-x86_64.pkg.tar.zst")
sha256sums=('94f0371e407883fcfc2a9ded4b5f313f50e595a39c6945e2e6355709fea70d6f')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r322.g6875037-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
