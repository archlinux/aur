pkgname=opencode-git-bin
pkgver=2.6.7.r212.g262817d
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r212.g262817d-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r212.g262817d/opencode-git-2.6.7.r212.g262817d-1-x86_64.pkg.tar.zst")
sha256sums=('d0274acf4bca8ed119b32b14f14a3a2f7fa8272eb9c2304037095affabe7ead8')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r212.g262817d-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
