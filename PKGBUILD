# Maintainer: MrToadie <toadie.linux@proton.me>
# Upstream: https://github.com/mrtoadie/go-velero-manager

pkgname=velero-manager
pkgver=0.3.0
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
sha256sums=('3813839d625d589c9f1c854632b1daf63ea6fc49779be42cb28424d3051c98d3')

build() {
  cd "$_repo-$pkgver"
  export CGO_ENABLED=0
  go build -trimpath -ldflags "-s -w -X main.version=v$pkgver" -o "$pkgname" .
}

package() {
  install -Dm755 "$_repo-$pkgver/$pkgname" "$pkgdir/usr/bin/$pkgname"
}
