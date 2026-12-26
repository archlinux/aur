# Maintainer: MrToadie <toadie.linux@proton.me>
# Upstream: https://github.com/mrtoadie/go-velero-manager

pkgname=velero-manager
pkgver=0.4.0
pkgrel=1
pkgdesc="Interactive terminal UI for managing Velero backups and schedules"
arch=('x86_64' 'aarch64')
url="https://github.com/mrtoadie/go-velero-manager"
license=('MIT')
groups=('kube-tools')
keywords=('kubernetes' 'velero' 'backup' 'disaster-recovery' 'kubectl' 'cli' 'tui' 'golang' 'homelab')
makedepends=('go')
_repo=go-velero-manager
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('1e7cc1a7c9f106c8139b2c43f9f5e65eb5e3e428f91e0f46a24ea79a8ac2fc70')

build() {
  cd "$_repo-$pkgver"
  export CGO_ENABLED=0
  go build -trimpath -ldflags "-s -w -X main.version=v$pkgver" -o "$pkgname" .
}

package() {
  install -Dm755 "$_repo-$pkgver/$pkgname" "$pkgdir/usr/bin/$pkgname"
}
