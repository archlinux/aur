# Maintainer: stormix <hello@stormix.co>
pkgname=deadlock-modmanager-git
pkgver=1.0.0.r16.g2868189
pkgrel=5
pkgdesc='A mod manager for the Valve game Deadlock (git)'
arch=('x86_64')
url='https://github.com/deadlock-mod-manager/deadlock-mod-manager'
license=('GPL-3.0-only')
options=('!debug')
makedepends=('git' 'cargo' 'nodejs' 'pnpm' 'protobuf' 'cmake' 'ninja')
depends=('gtk4' 'nss' 'nspr' 'alsa-lib' 'libcups' 'libxkbcommon-x11' 'mesa'
         'desktop-file-utils' 'xdg-utils' 'hicolor-icon-theme' 'openssl' 'bzip2'
         'glibc' 'libgcc' 'libstdc++' 'dbus' 'xdg-desktop-portal')
optdepends=('xdg-desktop-portal-gtk: file dialogs on desktops without a portal backend')
provides=("${pkgname%-git}")
conflicts=("${pkgname%-git}" "${pkgname%-git}-bin")
source=("${pkgname}::git+https://github.com/deadlock-mod-manager/deadlock-mod-manager.git")
sha256sums=('SKIP')

pkgver() {
    cd "${srcdir}/${pkgname}"
    git describe --tags --long --abbrev=7 --match 'v[0-9]*' \
        | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
    cd "${srcdir}/${pkgname}/apps/desktop"
    # The root impeccable devDependency pulls puppeteer, whose postinstall downloads Chrome.
    export PUPPETEER_SKIP_DOWNLOAD=1
    pnpm install --frozen-lockfile --filter @deadlock-mods/desktop...

    cd src-tauri
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
    export CC=gcc
    export CXX=g++
    export CFLAGS+=" -ffat-lto-objects"
    export CXXFLAGS+=" -ffat-lto-objects"
    export CARGO_TARGET_DIR="${srcdir}/${pkgname}/apps/desktop/target"
    # Match the nightly build to limit peak memory during linking.
    export CARGO_PROFILE_RELEASE_LTO="${CARGO_PROFILE_RELEASE_LTO:-thin}"
    export CARGO_PROFILE_RELEASE_CODEGEN_UNITS="${CARGO_PROFILE_RELEASE_CODEGEN_UNITS:-16}"
    export VITE_API_URL="https://api.deadlockmods.app"
    export VITE_WEB_URL="https://deadlockmods.app"
    export VITE_AUTH_URL="https://auth.deadlockmods.app"

    cd "${srcdir}/${pkgname}/apps/desktop"
    pnpm exec tauri build --no-bundle -- --frozen
}

package() {
    local _srcroot="${srcdir}/${pkgname}"
    local _tauri="${_srcroot}/apps/desktop/src-tauri"
    local _release="${_srcroot}/apps/desktop/target/release"
    local _lib="${pkgdir}/usr/lib/deadlock-modmanager"

    install -Dm644 "${_srcroot}/distribution/aur/deadlock-modmanager.desktop" \
        "${pkgdir}/usr/share/applications/deadlock-modmanager.desktop"

    # Chromium loads its libraries and locale packs relative to the executable.
    install -d "${pkgdir}/usr/bin" "${_lib}/locales"
    install -m755 "${_release}"/{deadlock-mod-manager,libcef.so,libvk_swiftshader.so,libvulkan.so.1} "${_lib}"
    install -m644 "${_release}"/{*.pak,icudtl.dat,v8_context_snapshot.bin,vk_swiftshader_icd.json} "${_lib}"
    install -m644 "${_release}"/locales/*.pak "${_lib}/locales"
    ln -s ../lib/deadlock-modmanager/deadlock-mod-manager "${pkgdir}/usr/bin/deadlock-modmanager"
    install -Dm644 "${_tauri}/icons/32x32.png" \
        "${pkgdir}/usr/share/icons/hicolor/32x32/apps/deadlock-modmanager.png"
    install -Dm644 "${_tauri}/icons/128x128.png" \
        "${pkgdir}/usr/share/icons/hicolor/128x128/apps/deadlock-modmanager.png"
    install -Dm644 "${_tauri}/icons/128x128@2x.png" \
        "${pkgdir}/usr/share/icons/hicolor/256x256/apps/deadlock-modmanager.png"
    install -Dm644 "${_tauri}/icons/icon.png" \
        "${pkgdir}/usr/share/icons/hicolor/512x512/apps/deadlock-modmanager.png"

    install -Dm644 "${_tauri}/dev.stormix.deadlock-mod-manager.metainfo.xml" \
        "${pkgdir}/usr/share/metainfo/dev.stormix.deadlock-mod-manager.metainfo.xml"
}
