# Maintainer: agony <27015 at riseup dot net>

pkgname=kubernetes-mcp-server-git
pkgver=r1422.7a6cf41
pkgrel=1
pkgdesc='Model Context Protocol (MCP) server for Kubernetes and OpenShift (git version)'
arch=('x86_64' 'aarch64' 'powerpc64le')
url='https://github.com/containers/kubernetes-mcp-server'
license=('Apache-2.0')
depends=('glibc')
makedepends=('git' 'go')
provides=('kubernetes-mcp-server')
conflicts=('kubernetes-mcp-server')
source=("kubernetes-mcp-server::git+${url}.git"
        'demo.kubeconfig')
sha256sums=('SKIP'
            '0ecdac7bcbde044afbf603e049b0493bb2eda037eed1fd3e63fc72f638bcd1b8')

pkgver() {
  cd kubernetes-mcp-server
  printf 'r%s.%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
  cd kubernetes-mcp-server
  export GOPATH="${srcdir}/gopath"
  go mod download -x -modcacherw
}

build() {
  cd kubernetes-mcp-server
  export GOPATH="${srcdir}/gopath"
  export CGO_CPPFLAGS="${CPPFLAGS}"
  export CGO_CFLAGS="${CFLAGS}"
  export CGO_CXXFLAGS="${CXXFLAGS}"
  export CGO_LDFLAGS="${LDFLAGS}"
  export GOFLAGS='-buildmode=pie -trimpath -buildvcs=false -mod=readonly -modcacherw'
  local version
  version=$(git describe --tags)
  go build -v -ldflags="-linkmode=external -X github.com/containers/kubernetes-mcp-server/pkg/version.Version=${version}" -o kubernetes-mcp-server ./cmd/kubernetes-mcp-server
  for shell in bash fish zsh; do
    ./kubernetes-mcp-server completion "${shell}" > "completion.${shell}"
  done
}

check() {
  cd kubernetes-mcp-server
  [[ "$(./kubernetes-mcp-server --version)" == "$(git describe --tags)" ]]
  [[ "$({ printf '%s\n' '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-06-18","capabilities":{},"clientInfo":{"name":"demo","version":"1.0"}}}' '{"jsonrpc":"2.0","id":2,"method":"tools/call","params":{"name":"configuration_view","arguments":{}}}'; sleep 1; } | KUBECONFIG="${srcdir}/demo.kubeconfig" ./kubernetes-mcp-server | tail -n1)" == '{"jsonrpc":"2.0","id":2,"result":{"content":[{"type":"text","text":"apiVersion: v1\nclusters:\n- cluster:\n    server: https://127.0.0.1:1\n  name: demo\ncontexts:\n- context:\n    cluster: demo\n    user: demo\n  name: demo\ncurrent-context: demo\nkind: Config\nusers:\n- name: demo\n  user:\n    token: demo\n"}]}}' ]]
}

package() {
  cd kubernetes-mcp-server
  install -Dm755 kubernetes-mcp-server -t "${pkgdir}/usr/bin"
  install -Dm644 completion.bash "${pkgdir}/usr/share/bash-completion/completions/kubernetes-mcp-server"
  install -Dm644 completion.fish "${pkgdir}/usr/share/fish/vendor_completions.d/kubernetes-mcp-server.fish"
  install -Dm644 completion.zsh "${pkgdir}/usr/share/zsh/site-functions/_kubernetes-mcp-server"
}
