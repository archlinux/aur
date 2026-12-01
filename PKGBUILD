# Maintainer: VConet <v-conet@outlook.com>

_pkgname=misterdownloadmanager
pkgname=${_pkgname}-git
pkgver=0.5.2.r613.gee96b2b
pkgrel=1
install=.install
pkgdesc='The ultimate open-source, clean-room download manager written from scratch in pure Rust for Windows, Mac, and Linux'
arch=('x86_64' 'aarch64')
url='https://github.com/anefzaoui/misterdownloadmanager'
license=('GPL-3.0-or-later')
depends=(
    'ca-certificates'
    'dbus'
    'gcc-libs'
    'glibc'
    'hicolor-icon-theme'
    'libglvnd'
    'libx11'
    'libxcursor'
    'libxi'
    'libxkbcommon'
    'libxkbcommon-x11'
    'libxrender'
    'wayland'
)

makedepends=(
    'git'
    'clang'
    'cargo'
    'cmake'
)

optdepends=(
    'xdg-desktop-portal: the system file and folder dialogs'
    'vulkan-icd-loader: the Vulkan drawing backend'
    'nodejs: a JavaScript runtime, which YouTube needs to list its qualities'
    'yt-dlp: video downloads, from YouTube and other sites'
    'ffmpeg: joining a video with its sound, and MP3/Opus/FLAC'
)

provides=("misterdownloadmanager")
conflicts=("misterdownloadmanager")

source=(
    "${pkgname}::git+${url}.git#branch=main"
    'misterdownloadmanager.desktop'
    'misterdownloadmanager.png'
)
sha256sums=(
    'SKIP'
    'c1dd49082a9f3923e868a26408572d5021c6ba7410ac97e90a4b085bc8e1893f'
    '05d80a3543eac870c39616d5922d5b58cd01d43030b5ab801e19ecc9ea1f7bcc'
)

options=(!lto)

pkgver() {
    cd "$pkgname"
    git describe --long --tags --abbrev=7 | sed 's/^v//; s/\([^-]*-g\)/r\1/; s/-/./g'
}

_pack_extension() {
    local kind=$1 manifest=$2 dst=$3 version=$4
    local f

    install -d "${dst}/_locales"
    for f in background.js video.js page.js popup.html popup.css popup.js popup-ui.js popup-downloads.js; do
        install -m644 "extension/${f}" "${dst}/${f}"
    done
    cp -r "extension/icons" "${dst}/"

    for f in extension/_locales/*/; do
        [[ ${kind} != firefox && ${f%/} == */si ]] && continue
        cp -r "${f}" "${dst}/_locales/"
    done
    [[ ${kind} == firefox && -d "${dst}/_locales/no" ]] && cp -r "${dst}/_locales/no" "${dst}/_locales/nb"

    sed "0,/\"version\"[[:space:]]*:[[:space:]]*\"[^\"]*\"/s//\"version\": \"${version}\"/" \
        "extension/${manifest}" > "${dst}/manifest.json"
}

build() {
    cd "$pkgname"
    # export CARGO_TARGET_DIR=target
    cargo build --locked --release
}

package() {
    cd "$pkgname"

    install -Dm755 "target/release/misterdownloadmanager" "${pkgdir}/usr/bin/misterdownloadmanager"
    install -Dm755 "target/release/misterdownloadmanager-cli" "${pkgdir}/usr/bin/misterdownloadmanager-cli"
    install -Dm755 "target/release/misterdownloadmanager-mcp" "${pkgdir}/usr/bin/misterdownloadmanager-mcp"
    install -Dm755 "target/release/misterdownloadmanager-nmhost" "${pkgdir}/usr/bin/misterdownloadmanager-nmhost"

    install -Dm755 "${srcdir}/misterdownloadmanager.desktop" "${pkgdir}/usr/share/applications/misterdownloadmanager.desktop"
    install -Dm644 "${srcdir}/misterdownloadmanager.png" "${pkgdir}/usr/share/icons/hicolor/512x512/apps/misterdownloadmanager.png"

    install -Dm644 "ATTRIBUTION.md" "${pkgdir}/usr/share/doc/${_pkgname}/ATTRIBUTION.md"
    install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${_pkgname}/LICENSE"


    # BUILD_EXT=true or 1 makepkg -si. Off by default
    if [[ ${BUILD_EXT:-0} == true  || ${BUILD_EXT:-0} == 1 ]]; then
        local _share="${pkgdir}/usr/share/${_pkgname}"
        local _version
        _version=$(sed -n 's/^version *= *"\([^"]*\)".*/\1/p' Cargo.toml | head -1)

        _pack_extension chromium manifest.json "${_share}/extension-chromium" "${_version}"
        _pack_extension firefox manifest.firefox.json "${srcdir}/extension-firefox" "${_version}"
        ( cd "${srcdir}/extension-firefox" && bsdtar --format zip -cf "${_share}/mdm-firefox.xpi" * )
    fi

    local _nm="${srcdir}/nm-manifests" _d
    "target/release/misterdownloadmanager-nmhost" --package-manifests "${_nm}"
    for _d in etc/opt/chrome etc/chromium etc/opt/edge usr/lib/mozilla; do
        install -Dm644 "${_nm}/${_d}/native-messaging-hosts/com.misterdownloadmanager.host.json" \
            "${pkgdir}/${_d}/native-messaging-hosts/com.misterdownloadmanager.host.json"
    done
}
