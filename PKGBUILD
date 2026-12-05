# Maintainer: Chapman <touch65536@gmail.com>

pkgname=spacex-grok-build
pkgver=3.33.23
pkgrel=1
pkgdesc="Grok Build (formerly Cursor) AI code editor by SpaceX with native Wayland auto-detection and Fcitx5 IME support"
arch=('x86_64' 'aarch64')
url="https://cursor.com"
license=('LicenseRef-Proprietary')
provides=('cursor' 'cursor-bin' 'grok-build-desktop')
conflicts=('cursor' 'cursor-bin' 'cursor-appimage' 'grok-build-desktop')
depends=(
    'alsa-lib'
    'at-spi2-core'
    'ca-certificates'
    'curl'
    'dbus'
    'expat'
    'gtk3'
    'libcups'
    'libdrm'
    'libxkbcommon'
    'libxkbfile'
    'mesa'
    'nss'
    'xdg-utils'
)
optdepends=(
    'apparmor: load the shipped cursor-sandbox AppArmor profile'
    'libsecret: keyring credential storage support'
    'vulkan-icd-loader: Vulkan GPU acceleration'
)
options=(!strip !debug)

source=(
    "grok-build.sh"
    "LICENSE"
)

_apt_base="https://downloads.cursor.com/aptrepo"
_deb_path_x86_64="pool/stable/c/cu/cursor_3.33.23_amd64.deb"
_deb_path_aarch64="pool/stable/c/cu/cursor_3.33.23_arm64.deb"

source_x86_64=("${pkgname}-${pkgver}-amd64.deb::${_apt_base}/${_deb_path_x86_64}")
source_aarch64=("${pkgname}-${pkgver}-arm64.deb::${_apt_base}/${_deb_path_aarch64}")

noextract=("${pkgname}-${pkgver}-"{amd64,arm64}.deb)

sha256sums=(
    'bcb733e7876cb32f218ccea603b2ad70cb9886d98717d35610c273ebb5b55f33'
    '507c54a9c3cab2b2343979b09cf65c96172813b9eac69cf53434e6361215d52b'
)

sha256sums_x86_64=(
    'a749006ac3349fba0f3563412e746d63cfc45ed503b7e7ee57a3b74e2cdfbd80'
)
sha256sums_aarch64=(
    '3259ca461333f27f99093982c89e009f3d5b1674ae666fdbd77b446013276ac8'
)

prepare() {
    local _deb_arch
    case "${CARCH}" in
        x86_64) _deb_arch="amd64" ;;
        aarch64) _deb_arch="arm64" ;;
    esac

    rm -f data.tar.*
    bsdtar -xf "${pkgname}-${pkgver}-${_deb_arch}.deb" 'data.tar.*'
}

package() {
    # Extract data from official deb
    bsdtar -xf data.tar.* -C "${pkgdir}"

    # Relocate Debian zsh vendor-completions to Arch site-functions
    if [[ -d "${pkgdir}/usr/share/zsh/vendor-completions" ]]; then
        install -d "${pkgdir}/usr/share/zsh/site-functions"
        mv "${pkgdir}/usr/share/zsh/vendor-completions"/* "${pkgdir}/usr/share/zsh/site-functions/"
        rmdir "${pkgdir}/usr/share/zsh/vendor-completions"
    fi

    # Install custom native Wayland + Fcitx5 launcher wrapper
    rm -f "${pkgdir}/usr/bin/grok-build" "${pkgdir}/usr/bin/cursor"
    install -Dm755 "${srcdir}/grok-build.sh" "${pkgdir}/usr/bin/grok-build"
    ln -sf grok-build "${pkgdir}/usr/bin/cursor"
    ln -sf grok-build "${pkgdir}/usr/bin/${pkgname}"

    # Route desktop entries through the Wayland/IME launcher wrapper
    for _desktop in "${pkgdir}/usr/share/applications"/*.desktop; do
        [[ -f "${_desktop}" ]] || continue
        sed -i 's|^Exec=/usr/share/cursor/cursor|Exec=/usr/bin/grok-build|' "${_desktop}"
        chmod 0644 "${_desktop}"
    done

    # SUID chrome-sandbox is only required when unprivileged user namespaces are unavailable
    if [[ -f "${pkgdir}/usr/share/cursor/chrome-sandbox" ]]; then
        if ! { [[ -L /proc/self/ns/user ]] && unshare --user true; } 2>/dev/null; then
            chmod 4755 "${pkgdir}/usr/share/cursor/chrome-sandbox"
        else
            chmod 0755 "${pkgdir}/usr/share/cursor/chrome-sandbox"
        fi
    fi

    # Install licenses
    install -Dm644 "${srcdir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    if [[ -f "${pkgdir}/usr/share/cursor/LICENSE.electron.txt" ]]; then
        install -Dm644 "${pkgdir}/usr/share/cursor/LICENSE.electron.txt" \
            "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.electron.txt"
    fi
    if [[ -f "${pkgdir}/usr/share/cursor/LICENSES.chromium.html" ]]; then
        install -Dm644 "${pkgdir}/usr/share/cursor/LICENSES.chromium.html" \
            "${pkgdir}/usr/share/licenses/${pkgname}/LICENSES.chromium.html"
    fi
}
