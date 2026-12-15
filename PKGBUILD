# Maintainer: Kino <cybao292261@163.com>

pkgname=clash-for-windows
pkgver=0.20.39.5
pkgrel=1
pkgdesc='Clash for Windows with Clash and Mihomo cores'
arch=('x86_64')
url='https://github.com/Z-Siqi/Clash-for-Windows_Chinese'
license=('MIT')
install=clash-for-windows.install
conflicts=('clash-for-windows-bin' 'clash-for-windows-chinese')

# Stripping packaged cores would invalidate the Service Mode hash allow-list.
options=(!strip !debug)

makedepends=(
    'nodejs' 'npm'
)

depends=(
    'alsa-lib' 'gtk3' 'libxss' 'mesa' 'nss'
)

optdepends=(
    'nftables: TUN mode required.'
    'iproute2: TUN mode required.'
)

# Release 0.20.39.5, commit 354fb1146d753b98d6b6ffdda37fd34f2c007b7f.
_srcname="Clash-for-Windows_Chinese-${pkgver}"
source=(
    "${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/${pkgver}.tar.gz"
    'cfw'
    'clash-for-windows.desktop'
    'geoip-build-date.patch'
)
sha256sums=('80ea9787e2b75b86f5173e76a897574b09525ba0f3f231e03aee6bb8b227e8a7'
            'c8ed98f04acaddd3621e236d6b954bfc3a488d13d41c7990ede867aea571bb8f'
            'e43885d3b033966383c2d90bc69bd477c747cff29f3aad894ad948bb98010e66'
            'd30bc62fdcb19182ad97bc801938ffa394e8b8b7214d5921b31f974ba2cd258d')

prepare() {
    cd "${srcdir}/${_srcname}"
    # Show the MMDB build date instead of its download/installation timestamp.
    patch -Np1 -i "${srcdir}/geoip-build-date.patch" || true
    # The 0.20.39.5 source tag still declares Opt-4 application metadata.
    sed -i 's/"version": "0\.20\.39\.4"/"version": "0.20.39.5"/g' \
        app/main/package.json app/main/package-lock.json
    sed -i 's/Opt-4/Opt-5/g' \
        app/main/dist/electron/entry/renderer/start-renderer.js \
        app/test/architecture/vue-runtime.test.js
    export npm_config_cache="${srcdir}/.npm"
    npm ci --no-audit --no-fund
    npm --prefix app/main ci --no-audit --no-fund
}

build() {
    cd "${srcdir}/${_srcname}"
    export npm_config_cache="${srcdir}/.npm"
    export XDG_CACHE_HOME="${srcdir}/.cache"
    npm run package:linux-x64
}

check() {
    cd "${srcdir}/${_srcname}"
    export npm_config_cache="${srcdir}/.npm"
    export XDG_CACHE_HOME="${srcdir}/.cache"
    npm test
}

package() {
    cd "${srcdir}/${_srcname}"
    local output_path
    output_path=$(node -p "require('./app/build/packages/linux-x64/latest.json').outputPath")
    local builddir="${srcdir}/${_srcname}/app/${output_path}"
    local appdir="${pkgdir}/opt/${pkgname}"

    if [[ ! -x "${builddir}/cfw" || ! -f "${builddir}/resources/app.asar" ||
          ! -f "${builddir}/chrome-sandbox" || -L "${builddir}/chrome-sandbox" ]]; then
        printf 'Electron source build is incomplete: %s\n' "${builddir}" >&2
        return 1
    fi

    install -d "${appdir}"
    cp -a --no-preserve=ownership "${builddir}/." "${appdir}/"
    # cp -a preserves the packager's private (0700) output directory mode.
    chmod 755 "${appdir}"
    # Pacman installs this helper as root; retain Chromium's sandbox.
    chmod 4755 "${appdir}/chrome-sandbox"

    install -Dm644 "${appdir}/LICENSE" \
        "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 "${appdir}/resources/static/imgs/icon_512.png" \
        "${pkgdir}/usr/share/pixmaps/clash.png"

    install -Dm755 "${srcdir}/cfw" "${pkgdir}/usr/bin/cfw"
    install -Dm644 "${srcdir}/clash-for-windows.desktop" \
        "${pkgdir}/usr/share/applications/clash-for-windows.desktop"
}
