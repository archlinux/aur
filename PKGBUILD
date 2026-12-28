# Maintainer: monsoon235 <29970829+monsoon235@users.noreply.github.com>
# Contributor: czyt <czytcn@gmail.com>

pkgname=deepseek-harness-desktop-bin
_pkgname=deepseek-harness
_pkgver=0.4.0-rc.1
pkgver=${_pkgver//-/}
pkgrel=1
pkgdesc='DeepSeek Harness desktop application (official prebuilt Electron shell and bundled dsh runtime)'
arch=('x86_64')
url='https://www.deepseek.com/harness'
license=('MIT')
makedepends=('patchelf')
depends=(
    'alsa-lib'
    'at-spi2-core'
    'bash'
    'cairo'
    'dbus'
    'expat'
    'glib2'
    'glibc'
    'gtk3'
    'libcups'
    'libgcc'
    'libsecret'
    'libstdc++'
    'libx11'
    'libxcb'
    'libxcomposite'
    'libxdamage'
    'libxext'
    'libxfixes'
    'libxkbcommon'
    'libxrandr'
    'mesa'
    'nspr'
    'nss'
    'pango'
    'systemd-libs'
    'xdg-utils'
    'zlib'
)
optdepends=(
    'libayatana-appindicator: system tray icon support'
    'libnotify: desktop notifications'
    'xdg-desktop-portal: native file dialogs on Wayland'
    'libxcrypt-compat: legacy crypt module in bundled Python runtime'
)
provides=('deepseek-harness-desktop')
conflicts=('deepseek-harness-desktop')
options=('!strip' '!debug')
_appimage="${_pkgname}-${_pkgver}-linux-${CARCH}.AppImage"
source=(
    "${_appimage}::https://download.deepseek.com/dsh-desk/bin/linux-x64/stable/${_appimage}"
    "LICENSE-${_pkgver}::https://raw.githubusercontent.com/deepseek-ai/deepseek-harness/dsh-v${_pkgver}/LICENSE"
    'deepseek-harness.sh'
    'deepseek-harness.desktop'
)
noextract=("${_appimage}")
sha512sums=(
    'ec1716ae3b53832ffbb05207ea472eb6b65f6e5074ff5560a75a166ad24bc8ae3d066390c2a61ad2b63fea264235345d4afaaea4e3534ef9be76a571eec204c6'
    '05447c65b475a487cdc6c440bace4e01d34bc93e38154be27d308e043cd622fc65041d1709aa272bf0ba7704f29a8835e5e4a2e9e8cc94d754a0e7b449a0d141'
    '8f574c68670d8911c05db72a62d00ad9c52cd031484a4d23636a1de463d8b708ae397743559ea33a3f1c0cbde06c7526dfe45bf7536207e0912a588e0ededed3'
    'c3981ffa948505e545503a916f7229cfcd521ecff4c77a7193cd80b759c03113763c77f6a106165bdad7725af50f6391a8ed2f6fc49401fd9bbb43b3f8cd464b'
)

prepare() {
    rm -rf "$srcdir/squashfs-root"
    chmod +x "$srcdir/${_appimage}"
    "$srcdir/${_appimage}" --appimage-extract >/dev/null
}

package() {
    local appdir="$pkgdir/usr/lib/${_pkgname}"
    install -d "$appdir"
    cp -a --no-preserve=ownership "$srcdir/squashfs-root/." "$appdir/"

    # Drop AppImage wrapper artifacts, stale bundled Ubuntu libs, and the AppImage-only
    # auto-updater config (upstream disables self-updates when app-update.yml is absent).
    rm -rf         "$appdir/AppRun"         "$appdir/.DirIcon"         "$appdir/deepseek-harness.desktop"         "$appdir/deepseek-harness.png"         "$appdir/usr"         "$appdir/resources/app-update.yml"         "$appdir/resources/app.asar.unpacked/dsh/node_modules/@deepseek-ai/node-addon-system-linux-x64/bin/musl"         "$appdir/resources/app.asar.unpacked/dsh/node_modules/@koromix/koffi-linux-x64/musl_x64" \
        "$appdir/resources/app.asar.unpacked/dsh/node_modules/@deepseek-ai/libreoffice-kit-linux-x64-glibc/program/program"/*-gdb.py \
        "$appdir/resources/runtime/primary-runtime/dependencies/python/share/man"

    # Strip insecure build-host RPATH/RUNPATH entries from bundled native libraries.
    patchelf --set-rpath '$ORIGIN' \
        "$appdir/resources/app.asar.unpacked/dsh/node_modules/sherpa-onnx-linux-x64/sherpa-onnx.node" \
        "$appdir/resources/runtime/primary-runtime/dependencies/python/lib/libtcl9.0.so" \
        "$appdir/resources/runtime/primary-runtime/dependencies/python/lib/libtcl9tk9.0.so"

    # Install licenses in standard location instead of duplicating inside /usr/lib.
    install -Dm644 "$srcdir/LICENSE-${_pkgver}" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 "$appdir/LICENSE.electron.txt" "$pkgdir/usr/share/licenses/$pkgname/LICENSE.electron.txt"
    install -Dm644 "$appdir/LICENSES.chromium.html" "$pkgdir/usr/share/licenses/$pkgname/LICENSES.chromium.html"
    rm -f "$appdir/LICENSE.electron.txt" "$appdir/LICENSES.chromium.html"

    # Normalize permissions (keep chrome-sandbox non-SUID; Arch uses unprivileged userns).
    chmod -R u=rwX,go=rX "$appdir"
    chmod 755 "$appdir/chrome-sandbox"

    install -Dm755 "$srcdir/deepseek-harness.sh" "$pkgdir/usr/bin/${_pkgname}"
    install -Dm644 "$srcdir/deepseek-harness.desktop" "$pkgdir/usr/share/applications/${_pkgname}.desktop"
    install -Dm644 "$srcdir/squashfs-root/resources/icon.png" "$pkgdir/usr/share/pixmaps/${_pkgname}.png"
}
