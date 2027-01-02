pkgname=opencode-git-bin
pkgver=2.7.0.r368.g657bf3e
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r368.g657bf3e-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r368.g657bf3e/opencode-git-2.7.0.r368.g657bf3e-1-x86_64.pkg.tar.zst")
sha256sums=('c92f1d80295fe27ad130d9aa8c6cca8656d5ef2ffb3d19687c82869f82c9ab30')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r368.g657bf3e-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
