# Maintainer: Smoolak <smoolak@gmail.com>

pkgname=mig-parted
pkgdesc='Declarative configuration and inspection of NVIDIA MIG devices'
pkgver=0.15.2
pkgrel=1
url=https://github.com/NVIDIA/mig-parted
arch=(x86_64)
license=(Apache-2.0)
makedepends=(go)
depends=(glibc nvidia-utils)
source=('mig-parted-0.15.2.tar.gz::https://github.com/NVIDIA/mig-parted/archive/refs/tags/v0.15.2.tar.gz')
sha256sums=('793583a6fd1faeff55daffe4203e79f4ad856dc082ee0408aca28d6b07d7b130')

prepare() {
  mv mig-parted-0.15.2 source
}

build() {
  cd source
  export GOTOOLCHAIN=local GOFLAGS='-mod=vendor -trimpath'
  # go-nvml resolves optional NVML entry points with dlopen at runtime. Eager
  # binding tries to resolve absent symbols before even --help can execute.
  LDFLAGS+=' -Wl,-z,lazy'
  go build -buildmode=pie -ldflags "-linkmode=external -extldflags '$LDFLAGS' -X github.com/NVIDIA/mig-parted/internal/info.version=v$pkgver -X github.com/NVIDIA/mig-parted/internal/info.gitCommit=e5488456142d04d27bf32520ee8e88d2e07d49c3" -o nvidia-mig-parted ./cmd/nvidia-mig-parted
}

check() {
  cd source
  GOTOOLCHAIN=local GOFLAGS=-mod=vendor go test -v ./cmd/... ./internal/... ./api/... ./pkg/...
}

package() {
  cd source
  install -Dm755 nvidia-mig-parted "$pkgdir/usr/bin/nvidia-mig-parted"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 THIRD_PARTY_NOTICES.md "$pkgdir/usr/share/licenses/$pkgname/THIRD_PARTY_NOTICES.md"
}
