# Maintainer: Yakov Till <yakov.till@gmail.com>
pkgname=crypt-desktop-bin
pkgver=0.2.6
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

# Upstream serves the artifact from a content-addressed path, so one sha256 is both the URL
# component and the checksum. A version bump edits pkgver and the two hashes together; prepare()
# fails the build when they disagree.
_sha_x86_64=bcdada8a8fc846c4f9de83737308559309ff968bbb6c06c3fee07ec4c61861d6
_sha_aarch64=807cb9dbbed5470603ad82bf09e8ae535c52ba3e011206728cd1a84146571740

source_x86_64=("${pkgname}-${pkgver}-x86_64.deb::https://anoma.ly/release/crypt/files/${_sha_x86_64}/Crypt-linux-x64.deb")
source_aarch64=("${pkgname}-${pkgver}-aarch64.deb::https://anoma.ly/release/crypt/files/${_sha_aarch64}/Crypt-linux-arm64.deb")
sha256sums_x86_64=("${_sha_x86_64}")
sha256sums_aarch64=("${_sha_aarch64}")

latestver() {
    curl -fsSL "https://anoma.ly/release/crypt/desktop/stable.json" | jq -r '.release.version'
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
