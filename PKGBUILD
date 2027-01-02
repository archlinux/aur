# Maintainer: devome <evinedeng@hotmail.com>

pkgname="webhookd"
pkgver=1.23.0
pkgrel=1
pkgdesc="A very simple webhook server launching scripts."
arch=('i686' 'pentium4' 'x86_64' 'arm' 'armv7h' 'armv6h' 'aarch64' 'riscv64')
url="https://github.com/ncarlier/${pkgname}"
license=("MIT")
makedepends=("go" "unzip")
backup=("etc/default/${pkgname}")
source=("${pkgname}-${pkgver}.zip::${url}/archive/refs/tags/v${pkgver}.zip"
        "${pkgname}.service"
        "${pkgname}.user.service")
sha256sums=('7da3253dd788917b3d63877050b3b626a840093d658783deb4825ab5b9cbd4a3'
            '7af5b5ad64cb1c094d00e4c2308d9676824a5bcc110b6a6b9bf1cc287683446f'
            'a1fee1e86abad4e00d88dd88a408fd7b5fd29fda35a480b77077db37eea63021')

build() {
    export CGO_CFLAGS="${CFLAGS}"
    export CGO_CPPFLAGS="${CPPFLAGS}"
    export CGO_CXXFLAGS="${CXXFLAGS}"
    local git_commit=$(unzip -qz "${pkgname}-${pkgver}.zip" | cut -c1-7)
    local build_time="$(date -u +'%Y-%m-%dT%H:%M:%SZ')"
    local ldflags=" \
        -s -w \
        -X ${url/https:\/\//}/pkg/version.Version=v${pkgver} \
        -X ${url/https:\/\//}/pkg/version.GitCommit=${git_commit} \
        -X ${url/https:\/\//}/pkg/version.Built=${build_time} \
        -extldflags '${LDFLAGS}'
    "

    cd "${pkgname}-${pkgver}"
    go build \
        -tags osusergo,netgo \
        -trimpath \
        -ldflags="$ldflags" \
        -o "${pkgname}"
}

package() {
    install -Dm644 "${pkgname}.service"         "${pkgdir}/usr/lib/systemd/system/${pkgname}.service"
    install -Dm644 "${pkgname}.user.service"    "${pkgdir}/usr/lib/systemd/user/${pkgname}.service"

    cd "${pkgname}-${pkgver}"
    install -Dm755 "${pkgname}"                 "${pkgdir}/usr/bin/${pkgname}"
    install -Dm644 "LICENSE"                    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 "etc/default/${pkgname}.env" "${pkgdir}/etc/default/${pkgname}"
    install -Dm644 {README.md,scripts/*.sh,scripts/examples/*} -t "${pkgdir}/usr/share/doc/${pkgname}"
}
