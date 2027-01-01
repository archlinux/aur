# Maintainer: Pakrohk <pakrohk@gmail.com>
pkgname=strata-gfx803-bin
pkgver=0.7.1
pkgrel=2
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
install="${pkgname}.install"

source=(
    "${_asset_name}::${url}/releases/download/v${pkgver}/${_asset_name}"
    "${pkgname}-LICENSE-${pkgver}::${url}/raw/v${pkgver}/LICENSE"
    "strata-wrapper.sh"
    "strata.desktop"
    "strata-gfx803.sysusers"
    "strata-gfx803.tmpfiles"
)

noextract=("${_asset_name}")

sha256sums=('8720a83a2927d68ffbc095c1347f00e3eb59f6e98b56447daac5830bbd3cc657'
            'c050b06dfc7a1b9912c1b6a2f015858fea76a37c6fa9243b2e1d47d762560715'
            '4b77f0670a3b56bf6094c1c962f14bd9c2eb8c3d68eec17de1f383e67c4a0323'
            '78e560c9e33414194c9fcaeb757bb87c84d5c2fb7394b588d067cb6b4e2e088b'
            '72d5dd242eb49d82bfa1d4b5cde9ab3fc261a2a3f9ace51a05e208326fe11968'
            'f7c787cb5d49f65bae4782f9ee88573f92a49bde7496b22af6ce6ba3c4d32723')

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

    # Let tmpfiles.d own/create /opt/strata-gfx803/install if empty;
    # if the tarball ships files inside it, apply group-writable SGID permissions
    if [[ -d "${pkgdir}${_appdir}/install" ]]; then
        if [[ -z "$(ls -A "${pkgdir}${_appdir}/install")" ]]; then
            rmdir "${pkgdir}${_appdir}/install"
        else
            chmod -R g+rwX "${pkgdir}${_appdir}/install"
            chmod 2775 "${pkgdir}${_appdir}/install"
        fi
    fi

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

    # Systemd sysusers & tmpfiles rules for secure group-writable install dir
    install -Dm644 "${srcdir}/strata-gfx803.sysusers" \
        "${pkgdir}/usr/lib/sysusers.d/strata-gfx803.conf"
    install -Dm644 "${srcdir}/strata-gfx803.tmpfiles" \
        "${pkgdir}/usr/lib/tmpfiles.d/strata-gfx803.conf"

    # Install MIT license (required by Arch packaging guidelines)
    install -Dm644 "${srcdir}/${pkgname}-LICENSE-${pkgver}" \
        "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
