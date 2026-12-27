pkgname=opencode-git-bin
pkgver=2.6.7.r545.gac35a26
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r545.gac35a26-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r545.gac35a26/opencode-git-2.6.7.r545.gac35a26-1-x86_64.pkg.tar.zst")
sha256sums=('d8ae224bb9333ba804425aad7f9a3cfd4d99be5851843abb0aa67be0350130e6')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r545.gac35a26-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
