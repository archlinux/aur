# Maintainer: devome <evinedeng@hotmail.com>

pkgname="chinesesubfinder"
_reponame=ChineseSubFinder
pkgver=0.55.3
pkgrel=3
pkgdesc="Automated Chinese subtitle download | 自动化中文字幕下载"
arch=('i686' 'pentium4' 'x86_64' 'arm' 'armv7h' 'armv6h' 'aarch64' 'riscv64')
url="https://github.com/${_reponame}/${_reponame}"
license=("MIT")
depends=("ffmpeg")
makedepends=("npm" "go")
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz"
        "${pkgname}.service"
        "${pkgname}.sysusers"
        "${pkgname}.user.service")
sha256sums=('d70a4ef95dc0762fff1762ce54e2b53d94c9a399be65658fccfe44093b9977bf'
            'cd5f85d90b7db81111adb87fd76dc7c848cc8432e89e8f95b51044297a395ad5'
            'cc3df12c95f8e467ef7cbf8a4e2abd7f863320be6f914ac0c1e77e68afaee1f8'
            '0613832db31340dfc4827be052d00f17a7272a3471b7df0af4dc172ab55b6ff0')

build() {
    export CGO_CPPFLAGS="${CPPFLAGS}"
    export CGO_CFLAGS="${CFLAGS}"
    export CGO_CXXFLAGS="${CXXFLAGS}"

    cd "${pkgname}-${pkgver}"
    npm --prefix frontend install
    npm --prefix frontend run build
    go mod tidy

    local ldflags=" \
        -s -w \
        -X main.AppVersion=v${pkgver} \
        -X main.LiteMode=true \
        -extldflags '${LDFLAGS}'
    "
    go build \
        -trimpath \
        -ldflags="$ldflags" \
        -o "${pkgname}" \
        ."/cmd/${pkgname}"
}

package() {
    install -Dm644 "${pkgname}.sysusers"     "${pkgdir}/usr/lib/sysusers.d/${pkgname}.conf"
    install -Dm644 "${pkgname}.service"      "${pkgdir}/usr/lib/systemd/system/${pkgname}.service"
    install -Dm644 "${pkgname}.user.service" "${pkgdir}/usr/lib/systemd/user/${pkgname}.service"

    cd "${pkgname}-${pkgver}"
    install -Dm755 "${pkgname}"              "${pkgdir}/usr/bin/${pkgname}"
    install -Dm644 LICENSE                   "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 README.md                 "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
