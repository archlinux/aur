# Maintainer: Fabio 'Lolix' Loli <fabio.loli@disroot.org> -> https://github.com/FabioLolix
# Maintainer: probecat <aur at probecat dot dev>
# Contributor: Bachitter Chahal <bachitterch@pm.me>

pkgname=pscale-cli
pkgver=0.367.0
pkgrel=3
pkgdesc='PlanetScale CLI client'
arch=(x86_64)
url='https://github.com/planetscale/cli'
license=(Apache-2.0)
depends=(glibc)
makedepends=(git go)
provides=(pscale)
conflicts=(pscale)
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/planetscale/cli/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('7d5ee0fdd77a0157219f8b490cd57cf1617bf2e073cf010c5a1249c0001f51e3')

build() {
  local _commit _date
  # Extracts commit id and commit time from source tarball
  _commit=$(gzip -cd "${pkgname}-${pkgver}.tar.gz" | git get-tar-commit-id)
  _date=$(TZ=UTC tar -tvzf "${pkgname}-${pkgver}.tar.gz" --full-time |
    awk 'NR==1 {print $4 "T" $5 "Z"}')

  cd "cli-${pkgver}/cmd/pscale"
  go build \
    -trimpath \
    -buildmode=pie \
    -mod=readonly \
    -modcacherw \
    -ldflags "-X main.version=${pkgver} -X main.commit=${_commit::8} -X main.date=${_date} \
      -linkmode external -extldflags \"${LDFLAGS}\"" \
    .
}

check() {
  cd "cli-${pkgver}"
  go test ./...
}

package() {
  cd "cli-${pkgver}/cmd/pscale"
  install -Dm755 pscale -t ${pkgdir}/usr/bin/
}
