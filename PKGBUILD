# Maintainer: Yakov Till <yakov.till@gmail.com>
pkgname=crypt-desktop-bin
pkgver=0.3.1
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
_sha_x86_64=a3a5c820e4b96d64f42fd781f0b825e29f920c4d7913ace98cc7250936b58abf
_sha_aarch64=4c7edb71f503ecb0b82596077284454e310e3fc069ff2a7a00e14484848fce38

source_x86_64=("${pkgname}-${pkgver}-x86_64.deb::https://anoma.ly/release/crypt/files/${_sha_x86_64}/Crypt-linux-x64.deb")
source_aarch64=("${pkgname}-${pkgver}-aarch64.deb::https://anoma.ly/release/crypt/files/${_sha_aarch64}/Crypt-linux-arm64.deb")
sha256sums_x86_64=('a3a5c820e4b96d64f42fd781f0b825e29f920c4d7913ace98cc7250936b58abf')
sha256sums_aarch64=('4c7edb71f503ecb0b82596077284454e310e3fc069ff2a7a00e14484848fce38')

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
    # The URL is content-addressed, so the checksum proves the bytes are the ones this
    # PKGBUILD names; this proves those bytes are the version it claims.
    local _payloadver
    _payloadver=$(bsdtar -xOf control.tar.* control | sed -nE 's/^Version: *//p')
    if [[ $_payloadver != "$pkgver" ]]; then
        printf 'error: the downloaded Crypt is version %s but this package is %s; upstream changed the release - check for a newer %s\n' \
            "$_payloadver" "$pkgver" "$pkgname" >&2
        return 1
    fi
}

package() {
    bsdtar -xf data.tar.* -C "$pkgdir"
}
