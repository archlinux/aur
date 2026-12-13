pkgname=opencode-git-bin
pkgver=2.5.1.r5417.gd8f936e
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5417.gd8f936e-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5417.gd8f936e/opencode-git-2.5.1.r5417.gd8f936e-1-x86_64.pkg.tar.zst")
sha256sums=('990f6f4ffa7ccd5f91c101b6f45de6b3d17c19d6ee8b9efe40d03f05f1903e6c')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5417.gd8f936e-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
