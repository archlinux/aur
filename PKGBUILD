# SPDX-License-Identifier: 0BSD
# Maintainer: XLWZ <xlwzforever@outlook.com>

pkgname=deepseek-harness-appimage
_pkgname=deepseek-harness
_pkgver=0.4.0-rc.2
pkgver=${_pkgver//-/}
pkgrel=1
pkgdesc='DeepSeek Harness desktop application (unpacked from official AppImage)'
arch=('x86_64')
url='https://www.deepseek.com/harness/'
license=('MIT' 'MPL-2.0' 'PSF-2.0' 'OFL-1.1' 'LicenseRef-chromium')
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
    'bubblewrap: full mount/PID-namespace sandboxing for agent tool execution'
    'libdbusmenu-glib: system tray context menu support (StatusNotifierItem)'
    'libnotify: desktop notifications'
    'xdg-desktop-portal: native file dialogs on Wayland'
    'libxcrypt-compat: legacy crypt module in bundled Python runtime'
)
makedepends=('patchelf')
provides=('deepseek-harness' 'deepseek-harness-desktop')
conflicts=('deepseek-harness' 'deepseek-harness-desktop')
options=('!strip' '!debug')

_appimage="${_pkgname}-${_pkgver}-linux-${CARCH}.AppImage"
source=(
    "${_appimage}::https://download.deepseek.com/dsh-desk/bin/linux-x64/stable/${_appimage}"
    "LICENSE-${_pkgver}::https://raw.githubusercontent.com/deepseek-ai/deepseek-harness/dsh-v${_pkgver}/LICENSE"
    "${_pkgname}.sh"
    "${_pkgname}.desktop"
)
noextract=("${_appimage}")
sha256sums=('12bd5c60a393b1cbe0fcaa2a39ce18e4ac0a82ce0524b33748fb662ee0648b4b'
            'ebb4f09972aee8608be255debaf78451a68e95c290f55c240dec2ecfa16ea6be'
            '68fdecb1d913d9b87b59b11e9f45669f77862be017d3d96d0998fb8e770f51c9'
            '1cd0af4f9cc70e58f14159363ee7e19d60bee7271085907334a54c86122855d2')

prepare() {
    rm -rf "$srcdir/squashfs-root" "$srcdir/appimage.bin"
    # Copy before chmod +x so read-only SRCDEST mounts (e.g. makechrootpkg) stay untouched.
    cp --reflink=auto -f "$srcdir/${_appimage}" "$srcdir/appimage.bin"
    chmod +x "$srcdir/appimage.bin"
    "$srcdir/appimage.bin" --appimage-extract >/dev/null
    rm -f "$srcdir/appimage.bin"
}

package() {
    local appdir="$pkgdir/usr/lib/${_pkgname}"

    install -d "$appdir"
    cp -a --no-preserve=ownership "$srcdir/squashfs-root/." "$appdir/"

    # Remove AppImage wrapper artifacts, bundled distro libs, auto-updater config
    # (pacman manages upgrades), unused musl/macOS/Windows binaries, sources, and manpages.
    rm -rf \
        "$appdir/AppRun" \
        "$appdir/.DirIcon" \
        "$appdir/${_pkgname}.desktop" \
        "$appdir/${_pkgname}.png" \
        "$appdir/usr" \
        "$appdir/resources/app-update.yml" \
        "$appdir/resources/app.asar.unpacked/dsh/node_modules/@deepseek-ai/node-addon-system-linux-x64/bin/musl" \
        "$appdir/resources/app.asar.unpacked/dsh/node_modules/@koromix/koffi-linux-x64/musl_x64" \
        "$appdir/resources/app.asar.unpacked/dsh/node_modules/@deepseek-ai/libreoffice-kit/frame-forwarding/prebuilds" \
        "$appdir/resources/app.asar.unpacked/dsh/node_modules/@deepseek-ai/libreoffice-kit/frame-forwarding/src" \
        "$appdir/resources/app.asar.unpacked/dsh/node_modules/@deepseek-ai/libreoffice-kit-linux-x64-glibc/sources" \
        "$appdir/resources/app.asar.unpacked/dsh/node_modules/@deepseek-ai/libreoffice-kit-linux-x64-glibc/program/program"/*-gdb.py \
        "$appdir/resources/app.asar.unpacked/dsh/node_modules/koffi/src" \
        "$appdir/resources/app.asar.unpacked/dsh/node_modules/koffi/vendor" \
        "$appdir/resources/runtime/bin/node.cmd" \
        "$appdir/resources/runtime/cli/command-path.ps1" \
        "$appdir/resources/runtime/primary-runtime/dependencies/pnpm/dist/vendor/fastlist-0.3.0-x64.exe" \
        "$appdir/resources/runtime/primary-runtime/dependencies/pnpm/dist/vendor/fastlist-0.3.0-x86.exe" \
        "$appdir/resources/runtime/primary-runtime/dependencies/pnpm/dist/node-gyp-bin/node-gyp.cmd" \
        "$appdir/resources/runtime/primary-runtime/dependencies/pnpm/dist/node_modules/node-gyp/gyp/gyp.bat" \
        "$appdir/resources/runtime/primary-runtime/dependencies/python/share/man"

    # Sanitize build-host/empty RPATH/RUNPATH entries on bundled native libraries.
    patchelf --set-rpath '$ORIGIN' \
        "$appdir/resources/app.asar.unpacked/dsh/node_modules/sherpa-onnx-linux-x64/sherpa-onnx.node"
    patchelf --remove-rpath \
        "$appdir/resources/runtime/primary-runtime/dependencies/python/lib/libtcl9.0.so" \
        "$appdir/resources/runtime/primary-runtime/dependencies/python/lib/libtcl9tk9.0.so"

    # Precompile bundled Python bytecode so /usr/lib stays clean (no untracked .pyc if run as root).
    "$appdir/resources/runtime/primary-runtime/dependencies/python/bin/python3.12" \
        -m compileall -f -q -j 0 -s "$pkgdir" -p / \
        "$appdir/resources/runtime/primary-runtime/dependencies/python/lib/python3.12"

    # Install licenses in standard location instead of duplicating inside /usr/lib.
    install -Dm644 "$srcdir/LICENSE-${_pkgver}" "$pkgdir/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 "$appdir/LICENSE.electron.txt" "$pkgdir/usr/share/licenses/${pkgname}/LICENSE.electron.txt"
    install -Dm644 "$appdir/LICENSES.chromium.html" "$pkgdir/usr/share/licenses/${pkgname}/LICENSES.chromium.html"
    install -Dm644 \
        "$appdir/resources/app.asar.unpacked/dsh/node_modules/@deepseek-ai/libreoffice-kit-linux-x64-glibc/licenses/LibreOffice-MPL-2.0.txt" \
        "$pkgdir/usr/share/licenses/${pkgname}/LibreOffice-MPL-2.0.txt"
    rm -f "$appdir/LICENSE.electron.txt" "$appdir/LICENSES.chromium.html"

    # Normalize permissions (keep chrome-sandbox non-SUID; Arch uses unprivileged userns).
    chmod -R u=rwX,go=rX "$appdir"
    chmod 755 "$appdir/chrome-sandbox" "$appdir/resources/runtime/cli/bin/dsh"

    install -Dm755 "$srcdir/${_pkgname}.sh" "$pkgdir/usr/bin/${_pkgname}"
    ln -s "/usr/lib/${_pkgname}/resources/runtime/cli/bin/dsh" "$pkgdir/usr/bin/dsh"
    install -Dm644 "$srcdir/${_pkgname}.desktop" "$pkgdir/usr/share/applications/${_pkgname}.desktop"
    install -Dm644 "$srcdir/squashfs-root/resources/icon.png" "$pkgdir/usr/share/pixmaps/${_pkgname}.png"
}
