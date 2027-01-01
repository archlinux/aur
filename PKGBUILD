# Maintainer: Pakrohk <pakrohk@gmail.com>
pkgname=strata-gfx803-bin
pkgver=0.7.1
pkgrel=3
_asset_name="strata-v0.2.47-gfx803-linux-${CARCH}.tar.gz"

pkgdesc="Strata (MoE inference engine) + web UI for AMD Polaris gfx803 (prebuilt binary)"
arch=('x86_64')
url="https://github.com/vramcalculator/strata-gfx803"
license=('MIT')
depends=('glibc' 'gcc-libs' 'numactl' 'bubblewrap' 'vulkan-icd-loader' 'vulkan-driver' 'hicolor-icon-theme')
optdepends=(
    'vulkan-radeon: AMD RADV Vulkan driver (recommended for Polaris)'
    'amdvlk: AMD proprietary Vulkan driver (alternative)'
    'mesa: software Vulkan fallback'
    'libnotify: desktop error notifications on launch failure'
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
            '2e0b73ca3d1ba98a05669044fae5e0ad4b511c012ef8154e2ff8659178545c31'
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

    # Ensure mountpoint exists for per-user bubblewrap bind mount
    install -d "${pkgdir}${_appdir}/install"

    # Wrapper launcher in PATH
    install -Dm755 "${srcdir}/strata-wrapper.sh" "${pkgdir}/usr/bin/strata"

    # Desktop entry
    install -Dm644 "${srcdir}/strata.desktop" \
        "${pkgdir}/usr/share/applications/io.github.lgse.Strata.desktop"

    # Install desktop icon from tarball (SVG preferred, PNG fallback)
    local _icon=""
    if [[ -f "${pkgdir}${_appdir}/io.github.lgse.Strata.svg" ]]; then
        _icon="${pkgdir}${_appdir}/io.github.lgse.Strata.svg"
    else
        _icon=$(find "${pkgdir}${_appdir}" -maxdepth 4 -type f \
            \( -iname 'io.github.lgse.Strata.svg' -o -iname '*strata*.svg' -o -iname '*logo*.svg' -o -iname '*icon*.svg' -o -iname 'favicon.svg' \) \
            -print | LC_ALL=C sort | head -n1 || true)
    fi

    if [[ -n $_icon ]]; then
        install -Dm644 "$_icon" \
            "${pkgdir}/usr/share/icons/hicolor/scalable/apps/io.github.lgse.Strata.svg"
    else
        _icon=$(find "${pkgdir}${_appdir}" -maxdepth 4 -type f \
            \( -iname 'io.github.lgse.Strata.png' -o -iname '*strata*.png' -o -iname '*logo*.png' -o -iname '*icon*.png' \) \
            -print | LC_ALL=C sort | head -n1 || true)
        if [[ -n $_icon ]]; then
            install -Dm644 "$_icon" \
                "${pkgdir}/usr/share/pixmaps/io.github.lgse.Strata.png"
        else
            echo "==> WARNING: No logo/icon file found inside ${_asset_name}; desktop entry will lack an icon." >&2
        fi
    fi

    # Install MIT license (required by Arch packaging guidelines)
    install -Dm644 "${srcdir}/${pkgname}-LICENSE-${pkgver}" \
        "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
