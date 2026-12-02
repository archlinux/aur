# Maintainer: Mahdi Sarikhani <mahdisarikhani@outlook.com>
# Contributor: Caleb Maclennan <caleb@alerque.com>
# Contributor: Gabriel Saillard (GitSquared) <gabriel@saillard.dev>
# Contributor: David Birks <david@tellus.space>
# Contributor: Simon Doppler (dopsi) <dop.simon@gmail.com>
# Contributor: dpeukert

pkgname=marktext
pkgver=0.24.0
pkgrel=1
pkgdesc="A simple and elegant open-source markdown editor that focused on speed and usability"
arch=('x86_64' 'aarch64')
url="https://marktext.me/"
license=('MIT')
_electron=electron45
depends=('bash' "${_electron}" 'glib2' 'glibc' 'libgcc' 'libsecret' 'libstdc++' 'libx11' 'libxkbfile')
makedepends=('nodejs' 'pnpm')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/marktext/marktext/archive/v${pkgver}.tar.gz"
        "${pkgname}.sh")
sha256sums=('5e9cb5e98fea8b3e961555b63d3211e4fb2c19aa3a8fe4579fbbcefe1963e9af'
            '0f1ce8eb888caada8e7774cbc89d81f2b62eb143fe3d185d009d42584cbe501b')

prepare() {
    cd "${pkgname}-${pkgver}"
    sed -i "s|process.resourcesPath|'/usr/lib/${pkgname}'|g" \
        packages/desktop/src/main/globalSetting.ts \
        packages/desktop/src/main/ipc/bootInfo.ts
    sed -i "s/@ELECTRON@/${_electron}/" "${srcdir}/${pkgname}.sh"
}

build() {
    cd "${pkgname}-${pkgver}"
    pnpm install --frozen-lockfile --ignore-scripts
    pnpm run build:linux --dir \
        --config.electronDist="/usr/lib/${_electron}" \
        --config.electronVersion="$(cat /usr/lib/${_electron}/version)"
}

package() {
    cd "${pkgname}-${pkgver}"
    case "${CARCH}" in
        x86_64) unpacked=linux-unpacked ;;
        aarch64) unpacked=linux-arm64-unpacked ;;
    esac
    install -Dm644 "dist/${unpacked}/resources/app.asar" -t "${pkgdir}/usr/lib/${pkgname}"
    cp -r "dist/${unpacked}/resources"/{app.asar.unpacked,icons,static} "${pkgdir}/usr/lib/${pkgname}"
    install -Dm755 "${srcdir}/${pkgname}.sh" "${pkgdir}/usr/bin/${pkgname}"
    install -Dm644 "packages/desktop/build/linux/${pkgname}.desktop" -t "${pkgdir}/usr/share/applications"
    install -Dm644 "packages/desktop/build/linux/${pkgname}.appdata.xml" -t "${pkgdir}/usr/share/metainfo"
    install -Dm644 packages/desktop/build/icons/icon.png "${pkgdir}/usr/share/pixmaps/${pkgname}.png"
    install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
