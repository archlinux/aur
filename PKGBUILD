pkgname=opencode-git-bin
pkgver=2.7.0.r214.g29507fd
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r214.g29507fd-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r214.g29507fd/opencode-git-2.7.0.r214.g29507fd-1-x86_64.pkg.tar.zst")
sha256sums=('cfcc3e071a2ef44015d78abb47e2c20dc661d2594c8df3bac7679cc8f69583b2')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r214.g29507fd-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
