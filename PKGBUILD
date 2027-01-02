# Maintainer: devome <evinedeng@hotmail.com>

pkgname=mdcng
pkgver=1.50.13
pkgrel=1
pkgdesc="MDC next generation - Yet another Movie Data Capture tool"
arch=('x86_64' 'aarch64')
url="https://github.com/mdc-ng/mdc-ng"
license=("LicenseRef-MDC-NG")
backup=("etc/conf.d/${pkgname}")
makedepends=("crane")
optdepends=("flaresolverr: for bypassing Cloudflare protection"
            "deeplx: for translation engine"
            "ollama: for translation engine")
source=("${pkgname}.env"
        "${pkgname}.service"
        "${pkgname}.user.service"
        "${pkgname}.sysusers"
        "LICENSE-STATUS.txt")
sha256sums=('6c0a3b72986007db8814a88f3d841fc14127b472ee42fc3a428861381fb6dcc3'
            '6e6003e90989ef87def289c640aec95a5ca49c53d2fa51361a6c99b6ccda118e'
            '66ebda6ad744ff8b083c1874ade00013a33ccd6ff18f469e9d835b534c8fbe97'
            '3bc76b2a929056e227aef20f43b2d7cdee385042a2fc0d309bae2f087a2c16f0'
            'a1f5a79121def2e115ba664642de2988e2b4db66b75fec2d7b0b380619bd3f6b')

prepare() {
    case "$CARCH" in
        x86_64)  _platform="linux/amd64" ;;
        aarch64) _platform="linux/arm64" ;;
        *)       echo "Unsupported architecture: $CARCH" >&2; exit 1 ;;
    esac
    mkdir -p "${pkgname}-${pkgver}-${CARCH}"
    crane export --platform "$_platform" "mdcng/mdc:v${pkgver}" - | tar -xf - -C "${pkgname}-${pkgver}-${CARCH}" || exit 1
}

package() {
    depends=("curl-impersonate" "ffmpeg" "libxml2-legacy")
    install -Dm644 "LICENSE-STATUS.txt"      "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-STATUS.txt"
    install -Dm600 "${pkgname}.env"          "${pkgdir}/etc/conf.d/${pkgname}"
    install -Dm644 "${pkgname}.env"          "${pkgdir}/usr/share/doc/${pkgname}/${pkgname}.env"
    install -Dm644 "${pkgname}.service"      "${pkgdir}/usr/lib/systemd/system/${pkgname}.service"
    install -Dm644 "${pkgname}.user.service" "${pkgdir}/usr/lib/systemd/user/${pkgname}.service"
    install -Dm644 "${pkgname}.sysusers"     "${pkgdir}/usr/lib/sysusers.d/${pkgname}.conf"
    
    cd "${pkgname}-${pkgver}-${CARCH}"
    install -Dm755 usr/local/bin/mdc_ng_app  "${pkgdir}/usr/bin/${pkgname}"

    cd "opt/frontend"
    find . -type f -exec install -Dm644 {}   "${pkgdir}/usr/share/${pkgname}/{}" \;
}
