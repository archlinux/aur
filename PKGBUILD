# Maintainer: adasjusk <adasjusk@oranges.lt>
pkgname=oranglauncher
pkgver=10.1.0
pkgrel=1
pkgdesc="Modular Minecraft launcher built from source (x86_64, i686, aarch64, riscv64)"
arch=('x86_64' 'i686' 'aarch64' 'riscv64')
url="https://oranges.lt"
license=('GPL-3.0-or-later')
depends=(
    glibc
    python
    pyside6
    python-requests
    python-pysocks
    python-cryptography
)
optdepends=(
    'qt6-webengine: embedded Microsoft login browser'
    'qt6-multimedia: launcher background music'
    'glfw: system GLFW library for Minecraft'
    'openal: system OpenAL library for Minecraft'
    'jre21-openjdk: Java 21 runtime for modern Minecraft'
)
makedepends=(python python-pip gcc patchelf)
conflicts=(oranglauncher-bin)
options=(!debug !strip !lto)

source=("OrangLaunch-${pkgver}.tar.gz::https://github.com/Orang-Studio/OrangLaunch/archive/refs/tags/${pkgver}.tar.gz"
        "oranglauncher.sh"
        "oranglauncher.desktop"
        "orange.png"
        "LICENSE"
        "oranglauncher-mime.xml")
sha256sums=('03be1831902981d271590cb23fa18a779a680189a7dcbc49d1c5482e75a9eede'
            '62c0b873ffe591f0d461f3653ff413c20d5fdbc22d5f56efc0e583ede37f8b8d'
            '3599e5fe7459761e7ebf98e42549ab7e7ca1558c6cf9b2190b4c40c6a9dcfb56'
            'ddbe0ca155b67fcfc1fecdba1cbc6a3aac5a2011316bbb4a222e1f48f8987968'
            '3972dc9744f6499f0f9b2dbf76696f2ae7ad8af9b23dde66d6af86c9dfb36986'
            '45079d36641c140b315e89a48ebdd2204a909d62f227591a7e78e69b326d7f68')

build() {
    cd "$srcdir/OrangLaunch-${pkgver}"
    # Build standalone Nuitka binary when PySide6 + Nuitka can compile cleanly;
    # fall back to system-Python + vendored minecraft_launcher_lib on architectures
    # where Nuitka/PySide6 wheels are unavailable (e.g. i686, riscv64).
    if python -c "import PySide6, nuitka" >/dev/null 2>&1; then
        python -m venv --system-site-packages build-venv
        build-venv/bin/pip install --no-cache-dir --no-deps minecraft_launcher_lib
        MLIB_VERSION_TXT=$(build-venv/bin/python -c "import pathlib, minecraft_launcher_lib; print(pathlib.Path(minecraft_launcher_lib.__file__).parent / 'version.txt')")
        build-venv/bin/python -m nuitka \
            --standalone \
            --assume-yes-for-downloads \
            --include-data-dir=oranglauncher=oranglauncher \
            --include-package=minecraft_launcher_lib \
            --include-data-files="$MLIB_VERSION_TXT=minecraft_launcher_lib/version.txt" \
            --enable-plugin=pyside6 \
            --include-qt-plugins=sensible,multimedia \
            --noinclude-qt-translations \
            --output-filename=launcher.bin \
            --output-dir=build \
            --remove-output \
            launcher.py || true
    fi
    if [ ! -x build/launcher.dist/launcher.bin ]; then
        mkdir -p build/vendor
        python -m pip install --no-cache-dir --no-deps --no-compile --target build/vendor minecraft_launcher_lib
    fi
}

package() {
    cd "$srcdir/OrangLaunch-${pkgver}"
    install -d "$pkgdir/usr/lib/oranglauncher"
    if [ -x build/launcher.dist/launcher.bin ]; then
        cp -r build/launcher.dist/. "$pkgdir/usr/lib/oranglauncher/"
    else
        install -Dm644 launcher.py "$pkgdir/usr/lib/oranglauncher/launcher.py"
        cp -r oranglauncher "$pkgdir/usr/lib/oranglauncher/oranglauncher"
        cp -r build/vendor "$pkgdir/usr/lib/oranglauncher/vendor"
    fi
    chmod -R a+rX "$pkgdir/usr/lib/oranglauncher"
    find "$pkgdir/usr/lib/oranglauncher" -type d -exec chmod 0755 {} +
    find "$pkgdir/usr/lib/oranglauncher" -type f -perm /111 -exec chmod 0755 {} +
    find "$pkgdir/usr/lib/oranglauncher" -type f ! -perm /111 -exec chmod 0644 {} +
    install -Dm755 "$srcdir/oranglauncher.sh" "$pkgdir/usr/bin/oranglauncher"
    install -Dm644 "$srcdir/oranglauncher.desktop" "$pkgdir/usr/share/applications/oranglauncher.desktop"
    install -Dm644 "$srcdir/orange.png" "$pkgdir/usr/share/icons/hicolor/256x256/apps/oranglauncher.png"
    install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 "$srcdir/oranglauncher-mime.xml" "$pkgdir/usr/share/mime/packages/oranglauncher.xml"
}
