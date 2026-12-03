# Maintainer: colibrisec <noreply@colibrisec.dev>
#
# This file is a template: CI (.github/workflows/release.yml, job
# aur-render) fills in the pkgver and sha256sums placeholders below with
# the release version and a real checksum before every push to
# aur.archlinux.org/ojo.git. Don't hand-edit pkgver/sha256sums here --
# edit the placeholders and let CI fill them in.
pkgname=ojo
pkgver=0.5.2
pkgrel=1
pkgdesc="Security scanner for dependencies, secrets, misconfiguration, and code"
arch=('x86_64' 'aarch64')
url="https://github.com/colibrisec/ojo"
license=('GPL-2.0-only')
makedepends=('go')
provides=('ojo')
conflicts=('ojo-bin')
source=("$pkgname-$pkgver.tar.gz::https://github.com/colibrisec/ojo/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('b45e07cbf670bee40178772262ddc54a7de5c1e2025690a31f7ef1a4efbca151')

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
