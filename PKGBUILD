# Maintainer: Yakov Till <yakov.till@gmail.com>
pkgname=crypt-desktop-bin
pkgver=0.3.0
pkgrel=1
pkgdesc="Local-first desktop mail client for Gmail and IMAP, with a local mail server and web UI"
arch=('x86_64' 'aarch64')
url="https://anoma.ly/crypt/"
# Upstream publishes no licence file or licence statement (the terms page grants use, not rights),
# so this is the most precise thing that can be said. Do not invent a text.
license=('unknown')
# Arch's `openssl` is OpenSSL 4; the client links libssl.so.3/libcrypto.so.3, which `openssl-3` provides.
# libvulkan and libglvnd are dlopened by wgpu: Vulkan first, OpenGL/EGL as fallback. libx11 is dlopened
# by the window backend; without it the X11 path fails to open a window.
depends=('dbus' 'fontconfig' 'freetype2' 'gcc-libs' 'harfbuzz' 'hicolor-icon-theme' 'libglvnd'
         'libx11' 'libxcb' 'libxkbcommon' 'openssl-3' 'sqlite' 'vulkan-icd-loader' 'wayland'
         'xdg-utils')
optdepends=('mesa: OpenGL fallback and software rendering'
            'nvidia-utils: Vulkan driver for NVIDIA GPUs'
            'vulkan-intel: Vulkan driver for Intel GPUs'
            'vulkan-radeon: Vulkan driver for AMD GPUs')
# Both ELF payloads are upstream's: the app is already stripped and the only symbol table left is
# libwgpu_native.so's (~400 KiB). Keeping the bytes upstream served is worth more than that.
options=('!strip' '!debug')

# Upstream serves the artifact from a content-addressed path, so the sha256 is the URL component:
# _update_metadata() rewrites it from the release manifest on a version bump, updpkgsums re-derives
# the checksum arrays from the payload, and prepare() rejects a payload whose version disagrees.
_sha_x86_64=9772f8f86eda1d07dfd162a993e69a807fe5eb272998bf00d52792d4fdf1e6f3
_sha_aarch64=c959c93bfeb62a640ee9f41c167bff49073a393e411dd5f415f2ba6736935977

source_x86_64=("${pkgname}-${pkgver}-x86_64.deb::https://anoma.ly/release/crypt/files/${_sha_x86_64}/Crypt-linux-x64.deb")
source_aarch64=("${pkgname}-${pkgver}-aarch64.deb::https://anoma.ly/release/crypt/files/${_sha_aarch64}/Crypt-linux-arm64.deb")
sha256sums_x86_64=('9772f8f86eda1d07dfd162a993e69a807fe5eb272998bf00d52792d4fdf1e6f3')
sha256sums_aarch64=('c959c93bfeb62a640ee9f41c167bff49073a393e411dd5f415f2ba6736935977')

latestver() {
    curl -fsSL "https://anoma.ly/release/crypt/desktop/stable.json" | jq -r '.release.version'
}

# Maintainer-side only; makepkg never calls it. source=() is static, so the hash that builds the
# URL cannot be fetched while the PKGBUILD is parsed without making every build depend on when it
# runs. The updater runs this after writing a new pkgver, which makes a version bump the only
# edit a maintainer makes. The manifest is the same document latestver() reads, so version and
# hashes cannot come from different releases.
_update_metadata() {
    local _manifest _x86_64 _aarch64
    _manifest=$(curl -fsSL https://anoma.ly/release/crypt/desktop/stable.json) || return 1
    if [[ $(jq -r '.release.version' <<<"${_manifest}") != "${pkgver}" ]]; then
        printf 'error: manifest is %s, pkgver is %s\n' "$(jq -r '.release.version' <<<"${_manifest}")" "${pkgver}" >&2
        return 1
    fi
    _x86_64=$(jq -er '.release.targets["linux-x64-deb"].sha256' <<<"${_manifest}") || return 1
    _aarch64=$(jq -er '.release.targets["linux-arm64-deb"].sha256' <<<"${_manifest}") || return 1
    sed -i -E "s|^_sha_x86_64=.*|_sha_x86_64=${_x86_64}|; s|^_sha_aarch64=.*|_sha_aarch64=${_aarch64}|" PKGBUILD
    printf '_sha_x86_64=%s\n_sha_aarch64=%s\n' "${_x86_64}" "${_aarch64}"
}

prepare() {
    local _payloadver
    _payloadver=$(bsdtar -xOf control.tar.* control | sed -nE 's/^Version: *//p')
    if [[ $_payloadver != "$pkgver" ]]; then
        printf 'error: payload is %s but pkgver is %s; update _sha_%s from\n  https://anoma.ly/release/crypt/desktop/stable.json\n' \
            "$_payloadver" "$pkgver" "$CARCH" >&2
        return 1
    fi
}

package() {
    bsdtar -xf data.tar.* -C "$pkgdir"
}
