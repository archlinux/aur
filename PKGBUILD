# Maintainer: Pakrohk <pakrohk@gmail.com>
pkgname=strata-gfx803-bin
pkgver=0.7.1
pkgrel=1
_asset_name="strata-v0.2.47-gfx803-linux-${CARCH}.tar.gz"

pkgdesc="Strata (MoE inference engine) + web UI for AMD Polaris gfx803 (prebuilt binary)"
arch=('x86_64')
url="https://github.com/vramcalculator/strata-gfx803"
license=('MIT')
depends=('glibc' 'gcc-libs' 'numactl' 'vulkan-icd-loader' 'vulkan-driver' 'hicolor-icon-theme')
optdepends=(
    'vulkan-radeon: AMD RADV Vulkan driver (recommended for Polaris)'
    'amdvlk: AMD proprietary Vulkan driver (alternative)'
    'mesa: software Vulkan fallback'
)
provides=('strata')
conflicts=('strata' 'strata-gfx803')
options=('!strip' '!debug')

source=(
    "${_asset_name}::${url}/releases/download/v${pkgver}/${_asset_name}"
    "${pkgname}-LICENSE-${pkgver}::${url}/raw/v${pkgver}/LICENSE"
    "strata-wrapper.sh"
    "strata.desktop"
)

noextract=("${_asset_name}")

sha256sums=('8720a83a2927d68ffbc095c1347f00e3eb59f6e98b56447daac5830bbd3cc657'
            'c050b06dfc7a1b9912c1b6a2f015858fea76a37c6fa9243b2e1d47d762560715'
            'c3f16c208e8399a84cfc532f2291607d0f1e14df3b9beeae56f2a0f2590934d8'
            '78e560c9e33414194c9fcaeb757bb87c84d5c2fb7394b588d067cb6b4e2e088b')

package() {
    local _appdir="/opt/strata-gfx803"
    install -d "${pkgdir}${_appdir}"

    # Extract the pre-built, self-contained runtime with root ownership
    tar -xf "${srcdir}/${_asset_name}" \
        -C "${pkgdir}${_appdir}" \
        --strip-components=1 \
        --no-same-owner

    # Drop bundled Python man pages to keep FHS clean
    rm -rf "${pkgdir}${_appdir}/control/python/share/man"

    # Wrapper launcher in PATH
    install -Dm755 "${srcdir}/strata-wrapper.sh" "${pkgdir}/usr/bin/strata"

    # Desktop entry
    install -Dm644 "${srcdir}/strata.desktop" \
        "${pkgdir}/usr/share/applications/io.github.lgse.Strata.desktop"

    # Copy icon from the tarball if present
    local _svg="${pkgdir}${_appdir}/io.github.lgse.Strata.svg"
    if [[ -f $_svg ]]; then
        install -Dm644 "$_svg" \
            "${pkgdir}/usr/share/icons/hicolor/scalable/apps/io.github.lgse.Strata.svg"
    fi

    # Install MIT license (required by Arch packaging guidelines)
    install -Dm644 "${srcdir}/${pkgname}-LICENSE-${pkgver}" \
        "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
