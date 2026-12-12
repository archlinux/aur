# Maintainer: TheGuit <theguit@theguit.net>
# Published by TheGuit/arkeep-aur.
pkgname='arkeep-agent'
pkgver=0.13.2
pkgrel=2
pkgdesc='Arkeep backup agent (restic-based), built from source'
url='https://github.com/arkeep-io/arkeep'
arch=('aarch64' 'armv7h' 'x86_64')
license=('Apache-2.0')
makedepends=('go')
optdepends=('docker: automatic container and volume discovery')
# arkeep-bin, an earlier AUR package of the agent, installs
# the same /usr/bin/arkeep-agent.
conflicts=('arkeep-agent-bin' 'arkeep-bin')
backup=('etc/arkeep/agent.env')
install=arkeep-agent.install
# The debug split package of a Go binary is empty of sources and namcap rejects it.
options=('!debug')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('69a4cdab1ac4c45267141952c18122e62a4a31c3e9a05d6dee381ea179393b0f')

prepare() {
  cd "arkeep-${pkgver}/agent"
  export GOTOOLCHAIN=local GOWORK=off GOPATH="${srcdir}/gopath" GOFLAGS='-modcacherw'
  go mod download
  # The agent embeds restic and rclone: fetch the versions pinned in deps.json,
  # whose SHA-256 the script checks, for the build architecture only.
  go run ./scripts/download_deps.go
}

build() {
  cd "arkeep-${pkgver}/agent"
  export GOTOOLCHAIN=local GOWORK=off GOPATH="${srcdir}/gopath" CGO_ENABLED=0
  export GOFLAGS='-buildmode=pie -trimpath -mod=readonly -modcacherw'
  go build -ldflags "-X main.version=${pkgver}" -o arkeep-agent ./cmd/agent
}

check() {
  cd "arkeep-${pkgver}/agent"
  ./arkeep-agent version
}

package() {
  cd "arkeep-${pkgver}"
  install -Dm755 agent/arkeep-agent "${pkgdir}/usr/bin/arkeep-agent"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"

  # The upstream unit targets /usr/local/bin.
  sed 's#/usr/local/bin/arkeep-agent#/usr/bin/arkeep-agent#' deploy/systemd/arkeep-agent.service \
    | install -Dm644 /dev/stdin "${pkgdir}/usr/lib/systemd/system/arkeep-agent.service"

  # Holds the agent secret: readable by root only, like the agent itself.
  printf '%s\n' 'ARKEEP_SERVER_ADDR=localhost:9090' 'ARKEEP_AGENT_SECRET=' '#ARKEEP_SERVER_HTTP_ADDR=https://arkeep.example.com' \
    | install -Dm600 /dev/stdin "${pkgdir}/etc/arkeep/agent.env"
}
