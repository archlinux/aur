pkgname=opencode-git-bin
pkgver=2.7.0.r226.gc5e80ee
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r226.gc5e80ee-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r226.gc5e80ee/opencode-git-2.7.0.r226.gc5e80ee-1-x86_64.pkg.tar.zst")
sha256sums=('7f6e50c46c15b7413dc6dd45848c3daf4698031289be0a956f1df05976272208')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r226.gc5e80ee-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
