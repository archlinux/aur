# Maintainer: Simon Paul <simonpaul@mailbox.org>

pkgname=twad-git
_pkgname=twad
pkgver=0.41.0.r0.g50022f7
pkgrel=1
pkgdesc='Manage DOOM engines and mods with the terminal wad launcher (development version)'
arch=('x86_64' 'aarch64')
url="https://github.com/zmnpl/twad"
license=('MIT')
makedepends=('go' 'git')
provides=('twad')
conflicts=('twad' 'twad-bin')
source=("git+https://github.com/zmnpl/twad.git")
sha256sums=('SKIP')

pkgver() {
  cd "$_pkgname"
  git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

build() {
  cd "$_pkgname"
  export CGO_ENABLED=0
  export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"
  go build -o $_pkgname .
}

package() {
  cd "$_pkgname"
  install -Dm755 $_pkgname "$pkgdir/usr/bin/$_pkgname"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$_pkgname/LICENSE"
}
