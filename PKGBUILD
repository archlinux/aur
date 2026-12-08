# Maintainer: ibrahemid <ibrahemid@gmail.com>
pkgname=writ-bin
_pkgname=jotra
_legacy_name=writ
pkgver=1.2.0
pkgrel=1
pkgdesc="Jotra, a light text editor for any text file, with full-text search and inline Markdown"
arch=('x86_64')
url="https://github.com/ibrahemid/jotra"
license=('MIT')
makedepends=('minisign')
depends=('glibc' 'fuse2' 'gtk3' 'webkit2gtk-4.1' 'alsa-lib')
optdepends=('appimagelauncher: desktop integration for AppImages')
provides=("${_pkgname}" "${_legacy_name}")
conflicts=("${_pkgname}" "${_legacy_name}")
options=('!strip')
# The signature is saved without a .sig suffix, which makepkg would read as a
# PGP signature; prepare() checks it with minisign instead.
source=("${_pkgname}-${pkgver}.AppImage::${url}/releases/download/v${pkgver}/Jotra_${pkgver}_amd64.AppImage"
        "${_pkgname}-${pkgver}.AppImage.minisign::${url}/releases/download/v${pkgver}/Jotra_${pkgver}_amd64.AppImage.sig"
        "LICENSE-${pkgver}::${url}/raw/v${pkgver}/LICENSE")
noextract=("${_pkgname}-${pkgver}.AppImage")
sha256sums=('2460ca68a428babfcb70bad35b89c17d2a8df0e1777e6909b64e7584c54ea539'
            'SKIP'
            'd957c6cfd8292045eb7bc6710d60e059830bb814d29d8b096cf350f2246adaf6')

# Base64-decoded from the updater pubkey at src-tauri/tauri.conf.json ("plugins.updater.pubkey").
_minisign_pubkey='RWT2Ic6WHdF65qf9kASdZd1XZWkUJbTZGCCEcnYK5DlCSDbKNEQX/OHk'

prepare() {
    base64 -d < "${srcdir}/${_pkgname}-${pkgver}.AppImage.minisign" \
        > "${srcdir}/${_pkgname}-${pkgver}.AppImage.minisig"
    minisign -V -P "${_minisign_pubkey}" \
        -m "${srcdir}/${_pkgname}-${pkgver}.AppImage" \
        -x "${srcdir}/${_pkgname}-${pkgver}.AppImage.minisig"
    chmod +x "${srcdir}/${_pkgname}-${pkgver}.AppImage"
    "${srcdir}/${_pkgname}-${pkgver}.AppImage" --appimage-extract >/dev/null
}

package() {
    local root="${srcdir}/squashfs-root"
    local opt="/opt/${_pkgname}"

    install -dm755 "${pkgdir}${opt}/"
    cp -r "${root}/"* "${pkgdir}${opt}/"
    # Jotra reads this marker and leaves updates to pacman.
    printf 'pacman\n' > "${pkgdir}${opt}/.package-manager"
    # The CLI picks its MCP dialect from the name it runs under, so the legacy
    # command runs a copy that carries the legacy name.
    if [ ! -e "${pkgdir}${opt}/usr/bin/${_legacy_name}" ]; then
        cp "${pkgdir}${opt}/usr/bin/${_pkgname}" "${pkgdir}${opt}/usr/bin/${_legacy_name}"
    fi
    chmod -R u+rwX,go+rX,go-w "${pkgdir}${opt}"

    # /usr/bin/jotra and /usr/bin/writ are the CLI from the payload, not the GUI
    # launcher, so `jotra file.rs` and `... | jotra` behave as documented. The
    # CLI launches the app through AppRun rather than usr/bin/jotra-tauri
    # directly, because AppRun sources the bundled GTK hook the payload's
    # libraries expect.
    install -dm755 "${pkgdir}/usr/bin"
    cat > "${pkgdir}/usr/bin/${_pkgname}" <<EOF
#!/bin/sh
: "\${JOTRA_GUI_BIN:=\${WRIT_GUI_BIN:-${opt}/AppRun}}"
export JOTRA_GUI_BIN
exec "${opt}/usr/bin/${_pkgname}" "\$@"
EOF
    cat > "${pkgdir}/usr/bin/${_legacy_name}" <<EOF
#!/bin/sh
: "\${JOTRA_GUI_BIN:=\${WRIT_GUI_BIN:-${opt}/AppRun}}"
export JOTRA_GUI_BIN
JOTRA_COMMAND_NAME=${_legacy_name}
export JOTRA_COMMAND_NAME
exec "${opt}/usr/bin/${_legacy_name}" "\$@"
EOF
    chmod 755 "${pkgdir}/usr/bin/${_pkgname}" "${pkgdir}/usr/bin/${_legacy_name}"

    # AppRun finds its hooks from the directory it was started in, so the
    # launcher paths exec it by its full path instead of linking to it.
    cat > "${pkgdir}/usr/bin/${_pkgname}-tauri" <<EOF
#!/bin/sh
exec "${opt}/AppRun" "\$@"
EOF
    chmod 755 "${pkgdir}/usr/bin/${_pkgname}-tauri"
    ln -s "${_pkgname}-tauri" "${pkgdir}/usr/bin/${_legacy_name}-tauri"

    # Tauri names the bundled entry and icons after the product and the main
    # binary: Jotra.desktop and jotra-tauri.png. Both are renamed to jotra here
    # so the desktop entry, the icon it points at, and /usr/bin/jotra agree.
    local applications="${pkgdir}/usr/share/applications"
    install -Dm644 "${root}/usr/share/applications/Jotra.desktop" \
        "${applications}/${_pkgname}.desktop"
    sed -i -e "s|^Exec=.*|Exec=${opt}/AppRun %U|" \
        -e "s|^Icon=.*|Icon=${_pkgname}|" \
        -e "s|^StartupWMClass=.*|StartupWMClass=${_pkgname}-tauri|" \
        "${applications}/${_pkgname}.desktop"
    # The legacy desktop id stays installed and hidden, so default-app entries
    # that name it keep resolving.
    sed -e '/^NoDisplay=/d' -e '/^\[Desktop Entry\]$/a NoDisplay=true' \
        "${applications}/${_pkgname}.desktop" > "${applications}/${_legacy_name}.desktop"
    chmod 644 "${applications}/${_legacy_name}.desktop"

    local icon rel
    while IFS= read -r -d '' icon; do
        rel="${icon#"${root}"/usr/share/icons/}"
        install -Dm644 "${icon}" \
            "${pkgdir}/usr/share/icons/${rel%/*}/${_pkgname}.png"
    done < <(find "${root}/usr/share/icons" -name "${_pkgname}-tauri.png" -print0)

    install -Dm644 "${srcdir}/LICENSE-${pkgver}" \
        "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
