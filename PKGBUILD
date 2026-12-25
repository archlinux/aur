# Maintainer: devome <evinedeng@hotmail.com>

pkgname=mdcng
pkgver=1.48.1
pkgrel=1
pkgdesc="MDC next generation - Yet another Movie Data Capture tool"
arch=('x86_64' 'aarch64')
url="https://github.com/mdc-ng/mdc-ng"
license=("Unknown")
backup=("etc/conf.d/${pkgname}")
makedepends=("crane")
optdepends=("flaresolverr: for bypassing Cloudflare protection"
            "deeplx: for translation engine"
            "ollama: for translation engine")
source=("${pkgname}.env"
        "${pkgname}.service"
        "${pkgname}.user.service"
        "${pkgname}.sysusers"
        "${pkgname}.tmpfiles")
sha256sums=('6c0a3b72986007db8814a88f3d841fc14127b472ee42fc3a428861381fb6dcc3'
            '3a9e9f2700d0b8562fd895331f75b6482eb743faffec3353ee3895c310d2b0d7'
            'f38ed331422c9ade69ee27debd88187b9ca3c2ec522dd416d8ae567be0a72964'
            '3bc76b2a929056e227aef20f43b2d7cdee385042a2fc0d309bae2f087a2c16f0'
            'cdc6873709839384913471ca23df63f76f53c2e9018330a03af8f8c7a714022e')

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
    
    install -Dm644 "${pkgname}.env"          "${pkgdir}/etc/conf.d/${pkgname}"
    install -Dm644 "${pkgname}.env"          "${pkgdir}/usr/share/doc/${pkgname}/${pkgname}.env"
    install -Dm644 "${pkgname}.service"      "${pkgdir}/usr/lib/systemd/system/${pkgname}.service"
    install -Dm644 "${pkgname}.user.service" "${pkgdir}/usr/lib/systemd/user/${pkgname}.service"
    install -Dm644 "${pkgname}.sysusers"     "${pkgdir}/usr/lib/sysusers.d/${pkgname}.conf"
    install -Dm644 "${pkgname}.tmpfiles"     "${pkgdir}/usr/lib/tmpfiles.d/${pkgname}.conf"
    
    cd "${pkgname}-${pkgver}-${CARCH}"
    install -Dm755 usr/local/bin/mdc_ng_app  "${pkgdir}/usr/bin/${pkgname}"

    cd "opt/frontend"
    find . -type f -exec install -Dm644 {}   "${pkgdir}/usr/share/${pkgname}/{}" \;
}
