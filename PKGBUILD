pkgname=opencode-git-bin
pkgver=2.7.0.r165.g74a10c4
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r165.g74a10c4-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r165.g74a10c4/opencode-git-2.7.0.r165.g74a10c4-1-x86_64.pkg.tar.zst")
sha256sums=('67ef4640dbe01e348d703787a45aff9e7a97e07cd7ce0eefd4005473133ca773')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r165.g74a10c4-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
