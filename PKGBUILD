# Maintainer: colibrisec <noreply@colibrisec.dev>
#
# This file is a template: CI (.github/workflows/release.yml, job
# aur-render) fills in the pkgver and sha256sums placeholders below with
# the release version and a real checksum before every push to
# aur.archlinux.org/ojo.git. Don't hand-edit pkgver/sha256sums here --
# edit the placeholders and let CI fill them in.
pkgname=ojo
pkgver=0.4.0
pkgrel=1
pkgdesc="Security scanner for dependencies, secrets, misconfiguration, and code"
arch=('x86_64' 'aarch64')
url="https://github.com/colibrisec/ojo"
license=('GPL-2.0-only')
makedepends=('go')
provides=('ojo')
conflicts=('ojo-bin')
source=("$pkgname-$pkgver.tar.gz::https://github.com/colibrisec/ojo/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('e7fb786a98b2e67a41363b31f7365b74c9566e03ad93cb87e241c69025da01c8')

build() {
  cd "$pkgname-$pkgver"
  export CGO_ENABLED=0
  go build -trimpath -ldflags "-s -w -X github.com/colibrisec/ojo/internal/cli.Version=v$pkgver" -o ojo .
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 ojo "$pkgdir/usr/bin/ojo"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
