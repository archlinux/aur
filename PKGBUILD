pkgname=opencode-git-bin
pkgver=2.6.7.r413.g0bbdc89
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r413.g0bbdc89-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r413.g0bbdc89/opencode-git-2.6.7.r413.g0bbdc89-1-x86_64.pkg.tar.zst")
sha256sums=('e4ce9daeefaeec3e83d07325977fc729aed0064ab9f36c531f5a2b170852f3d0')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r413.g0bbdc89-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}
