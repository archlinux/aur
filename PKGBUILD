# Maintainer: agony <27015 at riseup dot net>

pkgname=neo4j-mcp-git
pkgver=r1438.a036f9f
pkgrel=1
pkgdesc='Neo4j official MCP server (git version)'
arch=('x86_64' 'aarch64')
url='https://github.com/neo4j/mcp'
license=('GPL-3.0-only')
depends=('glibc')
makedepends=('git' 'go')
provides=('neo4j-mcp')
conflicts=('neo4j-mcp')
install=neo4j-mcp.install
source=("neo4j-mcp::git+${url}.git")
sha256sums=('SKIP')

pkgver() {
  cd neo4j-mcp
  printf 'r%s.%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
  cd neo4j-mcp
  export GOPATH="${srcdir}/gopath"
  go mod download -x -modcacherw
}

build() {
  cd neo4j-mcp
  export GOPATH="${srcdir}/gopath"
  export CGO_CPPFLAGS="${CPPFLAGS}"
  export CGO_CFLAGS="${CFLAGS}"
  export CGO_CXXFLAGS="${CXXFLAGS}"
  export CGO_LDFLAGS="${LDFLAGS}"
  export GOFLAGS='-buildmode=pie -trimpath -buildvcs=false -mod=readonly -modcacherw'
  local version
  version=$(git describe --tags)
  go build -v -ldflags="-linkmode=external -X main.Version=${version}" -o neo4j-mcp ./cmd/neo4j-mcp
}

check() {
  cd neo4j-mcp
  export GOPATH="${srcdir}/gopath"
  export GOFLAGS='-buildvcs=false -mod=readonly -modcacherw'
  go test ./...
}

package() {
  cd neo4j-mcp
  install -Dm755 neo4j-mcp -t "${pkgdir}/usr/bin"
}
