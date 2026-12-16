pkgname=opencode-git-bin
pkgver=2.5.1.r5763.g629c5d9
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5763.g629c5d9-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5763.g629c5d9/opencode-git-2.5.1.r5763.g629c5d9-1-x86_64.pkg.tar.zst")
sha256sums=('f18523f598c3e296b1b1de9e40c27cfa713f13103e3d729b77e668ef578f6f19')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5763.g629c5d9-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
