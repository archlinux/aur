pkgname=opencode-git-bin
pkgver=2.5.1.r5823.g9c7ebaa
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5825.gdbffa28-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5823.g9c7ebaa/opencode-git-2.5.1.r5825.gdbffa28-1-x86_64.pkg.tar.zst")
sha256sums=('623e6f75d63e185bd2f138a41602f54655d9fd95415390e5f6903d6a033841c4')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5825.gdbffa28-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
