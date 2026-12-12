# Maintainer: adasjusk <adasjusk@oranges.lt>
pkgname=oranglauncher-bin
pkgver=10.0.0
pkgrel=3
pkgdesc="Modular Minecraft launcher (prebuilt)"
arch=('x86_64')
url="https://oranges.lt"
license=('GPL-3.0-or-later')
depends=(
    glibc
    alsa-lib
    dbus
    fontconfig
    libegl
    libgl
    libpulse
    libxcomposite
    libxdamage
    libxkbcommon
    libxkbcommon-x11
    libxrandr
    libxtst
    nss
    pciutils
    xcb-util-cursor
    xcb-util-image
    xcb-util-keysyms
    xcb-util-renderutil
    xcb-util-wm
)
optdepends=(
    'glfw: system GLFW library for Minecraft'
    'openal: system OpenAL library for Minecraft'
    'jre21-openjdk: Java 21 runtime for modern Minecraft'
)
provides=(oranglauncher)
conflicts=(oranglauncher)
options=(!debug !strip)

source=("https://github.com/Orang-Studio/OrangLaunch/releases/download/${pkgver}/launcher_x64_linux_${pkgver}.tar.gz"
        "LICENSE"
        "oranglauncher.desktop"
        "oranglauncher-mime.xml"
        "orange.png")
sha256sums=('ed0e43ab986fb1e71123391c1abfa8591b45a15c601176c6ba6f8701727d331e'
            '3972dc9744f6499f0f9b2dbf76696f2ae7ad8af9b23dde66d6af86c9dfb36986'
            '3599e5fe7459761e7ebf98e42549ab7e7ca1558c6cf9b2190b4c40c6a9dcfb56'
            '45079d36641c140b315e89a48ebdd2204a909d62f227591a7e78e69b326d7f68'
            'ddbe0ca155b67fcfc1fecdba1cbc6a3aac5a2011316bbb4a222e1f48f8987968')

package() {
    install -d "$pkgdir/usr/lib/oranglauncher" "$pkgdir/usr/bin"
    tar -xzf "$srcdir/launcher_x64_linux_${pkgver}.tar.gz" -C "$pkgdir/usr/lib/oranglauncher"
    chmod -R a+rX "$pkgdir/usr/lib/oranglauncher"
    find "$pkgdir/usr/lib/oranglauncher" -type d -exec chmod 0755 {} +
    find "$pkgdir/usr/lib/oranglauncher" -type f -perm /111 -exec chmod 0755 {} +
    find "$pkgdir/usr/lib/oranglauncher" -type f ! -perm /111 -exec chmod 0644 {} +
    chmod 0755 "$pkgdir/usr/lib/oranglauncher/launcher.bin"

    cat <<'EOF' > "$pkgdir/usr/bin/oranglauncher"
#!/bin/sh
LIBDIR="/usr/lib/oranglauncher"
for p in "${LIBDIR}/PySide6/Qt/libexec/QtWebEngineProcess" "${LIBDIR}/PySide6/Qt/bin/QtWebEngineProcess" "${LIBDIR}/QtWebEngineProcess" "${LIBDIR}/PySide6/QtWebEngineProcess"; do
    if [ -x "$p" ]; then
        export QTWEBENGINEPROCESS_PATH="${QTWEBENGINEPROCESS_PATH:-$p}"
        break
    fi
done
for r in "${LIBDIR}/PySide6/Qt/resources" "${LIBDIR}" "${LIBDIR}/PySide6/resources"; do
    if [ -f "$r/qtwebengine_resources.pak" ]; then
        export QTWEBENGINE_RESOURCES_PATH="${QTWEBENGINE_RESOURCES_PATH:-$r}"
        break
    fi
done
for l in "${LIBDIR}/PySide6/Qt/translations/qtwebengine_locales" "${LIBDIR}/qtwebengine_locales" "${LIBDIR}/PySide6/Qt/resources/qtwebengine_locales"; do
    if [ -d "$l" ]; then
        export QTWEBENGINE_LOCALES_PATH="${QTWEBENGINE_LOCALES_PATH:-$l}"
        break
    fi
done
exec "${LIBDIR}/launcher.bin" "$@"
EOF
    chmod 0755 "$pkgdir/usr/bin/oranglauncher"

    install -Dm644 "$srcdir/oranglauncher.desktop" "$pkgdir/usr/share/applications/oranglauncher.desktop"
    install -Dm644 "$srcdir/orange.png" "$pkgdir/usr/share/icons/hicolor/256x256/apps/oranglauncher.png"
    install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 "$srcdir/oranglauncher-mime.xml" "$pkgdir/usr/share/mime/packages/oranglauncher.xml"
}
