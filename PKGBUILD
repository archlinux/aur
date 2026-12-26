# Maintainer: John Mylchreest <jmylchreest@gmail.com>
pkgname=histui-git
pkgver=0.0.15dev42
pkgrel=1
pkgdesc='Notification history browser and daemon for Linux desktops'
arch=('x86_64' 'aarch64')
url="https://github.com/jmylchreest/histui"
license=('MIT')
depends=('gtk4' 'libadwaita' 'gtk4-layer-shell' 'alsa-lib' 'fontconfig')
makedepends=('go' 'git')
options=('!debug')
provides=("histui=${pkgver}" "histuid=${pkgver}")
conflicts=('histui' 'histui-bin')
_helper=02e753e54d6c8b2fce4905083af46950d1a94aaf
source=(
    "histui::git+https://github.com/jmylchreest/histui.git#branch=main"
    "git-version-$_helper.sh::https://raw.githubusercontent.com/jmylchreest/gha/$_helper/git-version.sh"
)
sha256sums=(
    'SKIP'
    '9b23d77c6f20a07af22c419854b981388ade609d7da4ed496c264e61b2d272ab'
)

pkgver() {
    source "$srcdir/git-version-$_helper.sh" || return 1
    arch_pkgver "$srcdir/histui"
}

build() {
    cd "${srcdir}/histui"

    export CGO_ENABLED=0
    export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"

    local _commit="$(git rev-parse HEAD)"
    local _buildtime="$(date -u -d "@$(git log -1 --format=%ct)" +%Y-%m-%dT%H:%M:%SZ)"
    local _ldflags="-s -w -X main.version=${pkgver} -X main.commit=${_commit} -X main.buildTime=${_buildtime}"

    # histui CLI - pure Go, no CGO needed
    CGO_ENABLED=0 go build \
        -ldflags "${_ldflags}" \
        -o histui ./cmd/histui

    # histuid daemon - CGO-free; GTK4/libadwaita are runtime dependencies
    CGO_ENABLED=0 sh scripts/puregotk/go.sh build \
        -ldflags "${_ldflags}" \
        -o histuid ./cmd/histuid

    # Shell completions - generated from the freshly built native binary
    # so they always match the code being packaged.
    mkdir -p completions
    ./histui completion bash > completions/histui.bash
    ./histui completion zsh  > completions/_histui
    ./histui completion fish > completions/histui.fish
}

package() {
    cd "${srcdir}/histui"

    install -Dm755 histui "${pkgdir}/usr/bin/histui"
    install -Dm755 histuid "${pkgdir}/usr/bin/histuid"
    install -Dm644 contrib/histuid.service "${pkgdir}/usr/lib/systemd/user/histuid.service"
    install -Dm644 contrib/histuid-monitor.service "${pkgdir}/usr/lib/systemd/user/histuid-monitor.service"
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"

    # Install example config
    install -Dm644 docs/static/examples/histuid.toml "${pkgdir}/usr/share/doc/${pkgname}/histuid.toml.example"

    # Shell completions
    install -Dm644 completions/histui.bash "${pkgdir}/usr/share/bash-completion/completions/histui"
    install -Dm644 completions/_histui "${pkgdir}/usr/share/zsh/site-functions/_histui"
    install -Dm644 completions/histui.fish "${pkgdir}/usr/share/fish/vendor_completions.d/histui.fish"
}
