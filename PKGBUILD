# Maintainer: Miroaja <miro.pulkkinen@iki.fi>
pkgname=pam_konami-git
pkgver=r0.0000000
pkgrel=1
pkgdesc='PAM module that logs you in with a button code on a game controller'
arch=('x86_64' 'aarch64')
url='https://github.com/Miroaja/pam_konami'
license=('GPL-3.0-or-later')
depends=('pam' 'libevdev' 'systemd-libs' 'argon2')
makedepends=('git')
provides=('pam_konami')
conflicts=('pam_konami')
install=pam_konami.install
source=("$pkgname::git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd "$pkgname"
  printf 'r%s.%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

build() {
  cd "$pkgname"
  # WERROR= so a new compiler warning does not stop the build.
  make WERROR=
}

package() {
  cd "$pkgname"
  make DESTDIR="$pkgdir" install
}
