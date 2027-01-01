
# Maintainer: Ante Laurijssen <va2bbw@gmail.com>

pkgname=allai-chat-appimage
pkgver=2.0.0
pkgrel=3
pkgdesc="All your AI chats in one app: vertical tabs, isolated sessions per service, local history search"
arch=('x86_64')
url="https://github.com/sotger/allai-chat"
license=('MIT')

depends=(
    'bash'
    'fuse2'
    'zlib'
    'hicolor-icon-theme'
)

provides=("allai-chat=${pkgver}")
conflicts=('allai-chat')

options=('!strip' '!debug')

_appimage="ALLAI-CHAT-${pkgver}-${CARCH}.AppImage"
_license="LICENSE-${pkgver}"

source=(
    "${_license}::${url}/raw/refs/tags/v${pkgver}/LICENSE"
)

source_x86_64=(
    "${_appimage}::${url}/releases/download/v${pkgver}/${_appimage}"
)

noextract=("${_appimage}")

sha256sums=(
    '973e412e82d38cbfdd2e6b3b60ef121edb2c875f4115ba7347f9739577a3909c'
)

sha256sums_x86_64=(
    '46643fe304430e4018b20ef380532a22c6d53f6b76a5ea0905426d4bd042f82a'
)

prepare() {
    cd "${srcdir}"

    rm -rf squashfs-root
    chmod +x "${_appimage}"

    # Extract AppImage for desktop integration.
    "./${_appimage}" --appimage-extract > /dev/null

    # Verify required files.
    [[ -f squashfs-root/allai-chat.desktop ]] || {
        printf 'ERROR: Desktop entry not found\n' >&2
        return 1
    }

    [[ -f squashfs-root/usr/share/icons/hicolor/1024x1024/apps/allai-chat.png ]] || {
        printf 'ERROR: Application icon not found\n' >&2
        return 1
    }

    [[ -s "${_license}" ]] || {
        printf 'ERROR: Upstream license not found\n' >&2
        return 1
    }
}

package() {
    # Install original AppImage.
    install -Dm755 \
        "${srcdir}/${_appimage}" \
        "${pkgdir}/opt/${pkgname}/${_appimage}"

    # Install desktop entry.
    install -Dm644 \
        "${srcdir}/squashfs-root/allai-chat.desktop" \
        "${pkgdir}/usr/share/applications/allai-chat.desktop"

    # Replace AppImage launcher and remove AppImage metadata.
    sed -i \
        -e 's|^Exec=AppRun.*|Exec=/usr/bin/allai-chat --no-sandbox %U|' \
        -e '/^X-AppImage-Version=/d' \
        -e '/^TryExec=/d' \
        "${pkgdir}/usr/share/applications/allai-chat.desktop"

    grep -q '^Exec=/usr/bin/allai-chat --no-sandbox %U$' \
        "${pkgdir}/usr/share/applications/allai-chat.desktop" || {
        printf 'ERROR: Failed to rewrite Exec= in desktop entry\n' >&2
        return 1
    }

    # Install application icon in standard pixmaps directory.
    install -Dm644 \
        "${srcdir}/squashfs-root/usr/share/icons/hicolor/1024x1024/apps/allai-chat.png" \
        "${pkgdir}/usr/share/pixmaps/allai-chat.png"

    # Install upstream license.
    install -Dm644 \
        "${srcdir}/${_license}" \
        "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"

    # Install launcher.
    install -Dm755 /dev/stdin \
        "${pkgdir}/usr/bin/allai-chat" <<EOF
#!/bin/sh
export ALLAI_DISABLE_AUTO_UPDATE=1
exec /opt/${pkgname}/${_appimage} "\$@"
EOF
}
