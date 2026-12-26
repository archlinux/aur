# Maintainer: Yoann Laissus <yoann.laissus@gmail.com>
pkgname=claude-sync
pkgver=1.17.2
pkgrel=1
pkgdesc='Sync Claude Code sessions across devices using encrypted cloud storage'
arch=(x86_64 aarch64)
url=https://github.com/tawanorg/claude-sync
license=(MIT)
depends=(glibc diffutils)
makedepends=(go)
source=(
    "${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz"
    'disable-self-update.patch'
)
sha256sums=('6d3664548c92a86158f41b8b070d4024bcfa1ce4998747a5e72e9207be62a9df'
            'cb790d7e48a9bad2828cccf83abeafe32e5de7b8bb3386656bed1e279431183d')

_goenv() {
    export GOPATH="${srcdir}/gopath"
    export GOTOOLCHAIN=local
    export CGO_ENABLED=1
    export CGO_CPPFLAGS="${CPPFLAGS}"
    export CGO_CFLAGS="${CFLAGS}"
    export CGO_CXXFLAGS="${CXXFLAGS}"
    export CGO_LDFLAGS="${LDFLAGS}"
    export GOFLAGS='-buildmode=pie -trimpath -mod=readonly -modcacherw'
}

prepare() {
    cd "${pkgname}-${pkgver}"
    # Updates must go through pacman, not overwrite /usr/bin/claude-sync
    patch -Np1 -i "${srcdir}/disable-self-update.patch"

    _goenv
    go mod download
}

build() {
    cd "${pkgname}-${pkgver}"
    _goenv
    go build -o "${pkgname}" \
        -ldflags "-compressdwarf=false -linkmode=external -X main.version=${pkgver}" \
        ./cmd/claude-sync

    local shell
    for shell in bash zsh fish; do
        ./"${pkgname}" completion "${shell}" > "completion.${shell}"
    done
}

check() {
    cd "${pkgname}-${pkgver}"
    _goenv
    # Keep the tests away from the real ~/.claude and ~/.claude-sync
    export GOCACHE="$(go env GOCACHE)"
    mkdir -p "${srcdir}/home"
    HOME="${srcdir}/home" go test ./...
}

package() {
    cd "${pkgname}-${pkgver}"
    install -Dm755 "${pkgname}" "${pkgdir}/usr/bin/${pkgname}"

    install -Dm644 completion.bash "${pkgdir}/usr/share/bash-completion/completions/${pkgname}"
    install -Dm644 completion.zsh "${pkgdir}/usr/share/zsh/site-functions/_${pkgname}"
    install -Dm644 completion.fish "${pkgdir}/usr/share/fish/vendor_completions.d/${pkgname}.fish"

    install -Dm644 README.md SECURITY-AUDIT.md docs/*.md -t "${pkgdir}/usr/share/doc/${pkgname}"
    # Upstream ships no LICENSE file, the README holds the only license statement
    install -dm755 "${pkgdir}/usr/share/licenses/${pkgname}"
    ln -s "/usr/share/doc/${pkgname}/README.md" "${pkgdir}/usr/share/licenses/${pkgname}/README.md"
}
