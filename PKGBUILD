# Maintainer: Vyacheslav Konovalov <🦀vk@protonmail.com>

_pkgname=ruston-mail
pkgname=${_pkgname}-bin
pkgver=0.12.0
pkgrel=1
pkgdesc='Unofficial native desktop client for Proton Mail written in Rust'
arch=('x86_64' 'aarch64')
url='https://github.com/luiscuellar31/ruston-mail'
license=('MIT')
depends=(
    'dbus'
    'fontconfig'
    'gcc-libs'
    'glibc'
    'hicolor-icon-theme'
    'libglvnd'
    'libx11'
    'libxcb'
    'libxcursor'
    'libxi'
    'libxkbcommon'
    'libxkbcommon-x11'
    'libxrender'
    'wayland'
)
optdepends=(
    'org.freedesktop.secrets: store credentials securely in the system keyring'
    'xdg-desktop-portal: native file dialogs for attachments'
)
makedepends=('7zip')
provides=("${_pkgname}=${pkgver}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')

_appimage="${_pkgname}-${pkgver}-${CARCH}.AppImage"
_release_url="https://github.com/luiscuellar31/ruston-mail/releases/download/v${pkgver}"

# Arch names are spelled out rather than using ${CARCH}: makepkg --printsrcinfo
# evaluates every source_<arch> array with the host's CARCH.
source_x86_64=(
    "${_release_url}/${_pkgname}-${pkgver}-x86_64.AppImage"
)
source_aarch64=(
    "${_release_url}/${_pkgname}-${pkgver}-aarch64.AppImage"
)
noextract=(
    "${_pkgname}-${pkgver}-x86_64.AppImage"
    "${_pkgname}-${pkgver}-aarch64.AppImage"
)

b2sums_x86_64=('952173791f6d4e104fe7b2b26dd8666e1ac0827e4d090a52a45ec35922c8b4803d6a9b177282160f8da2cbde0cfc007f5d0bbdd5a8ec9990df30bfd183ae67a5')
b2sums_aarch64=('ebb753761be4b068096a7de478426d1e6f54aac99863053e1e89e272f19f506ee1584c939e4775de7d01913d3b0cf0f19818e84d476fbf343ee7416b468d96e7')

prepare() {
    # Extract binaries and metadata with 7z rather than executing the AppImage runtime;
    # bundled usr/lib/* libraries are omitted so system libraries are used instead.
    rm -rf squashfs-root
    7z x -osquashfs-root -y "${_appimage}" \
        usr/bin \
        usr/share/applications \
        usr/share/doc/ruston-mail \
        usr/share/icons \
        usr/share/metainfo >/dev/null
}

package() {
    install -Dm755 squashfs-root/usr/bin/ruston \
        "${pkgdir}/usr/bin/ruston"
    install -Dm755 squashfs-root/usr/bin/ruston-cli \
        "${pkgdir}/usr/bin/ruston-cli"

    install -Dm644 \
        squashfs-root/usr/share/applications/com.luiscuellar.ruston-mail.desktop \
        "${pkgdir}/usr/share/applications/com.luiscuellar.ruston-mail.desktop"

    local size
    for size in 16 24 32 48 64 128 256 512; do
        install -Dm644 \
            "squashfs-root/usr/share/icons/hicolor/${size}x${size}/apps/com.luiscuellar.ruston-mail.png" \
            "${pkgdir}/usr/share/icons/hicolor/${size}x${size}/apps/com.luiscuellar.ruston-mail.png"
    done

    install -Dm644 \
        squashfs-root/usr/share/metainfo/com.luiscuellar.ruston-mail.appdata.xml \
        "${pkgdir}/usr/share/metainfo/com.luiscuellar.ruston-mail.appdata.xml"

    # Settings looks for THIRD_PARTY_NOTICES.txt under ../share/doc/ruston-mail
    # relative to the executable (src/licenses.rs).
    install -Dm644 squashfs-root/usr/share/doc/ruston-mail/THIRD_PARTY_NOTICES.txt \
        "${pkgdir}/usr/share/doc/${_pkgname}/THIRD_PARTY_NOTICES.txt"

    install -Dm644 squashfs-root/usr/share/doc/ruston-mail/LICENSE \
        "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    ln -s "/usr/share/doc/${_pkgname}/THIRD_PARTY_NOTICES.txt" \
        "${pkgdir}/usr/share/licenses/${pkgname}/THIRD_PARTY_NOTICES.txt"
}
