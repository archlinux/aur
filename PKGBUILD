# Maintainer: wingsummer <wing-summer@qq.com>

pkgname=winghexexplorer2
pkgver=3.1.0
pkgrel=1
pkgdesc='一个自由强大跨平台的十六进制编辑器 / A free, powerful, cross-platform hex editor'
arch=(x86_64 aarch64 riscv64)
url='https://github.com/Wing-summer/WingHexExplorer2'
license=(AGPL-3.0-only)
depends=(qt6-base qt6-svg qt6-tools openssl libffi shared-mime-info desktop-file-utils hicolor-icon-theme)
makedepends=(git cmake ninja clang python python-pip qt6-doc patchelf)
makedepends_riscv64=(zstd)
optdepends=('qt6-translations: Qt dialog translations')
conflicts=(winghexexplorer2-git)
source=("git+${url}.git#tag=v${pkgver}")
sha256sums=(SKIP)
options=(!strip)

prepare() {
    cd "$srcdir/WingHexExplorer2"
    sed -i 's|git@github.com:|https://github.com/|g' .gitmodules
    git submodule sync
    git submodule update --init
    git submodule foreach --recursive "
        if [ -f .gitmodules ]; then
            sed -i 's|git@github.com:|https://github.com/|g' .gitmodules
            git submodule sync
        fi
    "
    git submodule update --init --recursive
    if [[ $CARCH == riscv64 ]]; then
        # The generator's bundled libclang has no RISC-V wheel.
        python -m venv "$srcdir/codegen"
        "$srcdir/codegen/bin/python" packaging/release.py prepare-system-codegen
    fi
}

build() {
    local flags=(-DCMAKE_BUILD_TYPE=Release "-DWINGHEX_PACKAGE_VERSION=$pkgver")
    if [[ $CARCH == riscv64 ]]; then
        flags+=(
            -DWINGHEX_USE_SYSTEM_CLANG=ON
            -DWINGLUAUQT_BOOTSTRAP_PYTHON=OFF
            "-DPython3_EXECUTABLE=$srcdir/codegen/bin/python"
            -DCPPTRACE_USE_EXTERNAL_ZSTD=ON
            -DWINGHEX_ENABLE_IPO=OFF
        )
    fi
    cmake -S "$srcdir/WingHexExplorer2" -B "$srcdir/build" -G Ninja "${flags[@]}"
    cmake --build "$srcdir/build"
}

package() {
    local app=WingHexExplorer2 id=com.wingsummer.winghexexplorer2
    local prefix="$pkgdir/usr/lib/$pkgname" share="$pkgdir/usr/share"
    local file component
    cd "$srcdir/$app"

    for component in WingHexPayload LuauModules LuauDefinitions; do
        cmake --install "$srcdir/build" --prefix "$prefix" --component "$component"
    done
    install -d "$prefix/scripts" "$prefix/plugin" "$prefix/certs" "$pkgdir/usr/bin"
    patchelf --set-rpath '$ORIGIN/lib' "$prefix/$app"
    ln -s "../lib/$pkgname/$app" "$pkgdir/usr/bin/$app"

    install -Dm644 -t "$share/applications" packaging/"$id"*.desktop
    install -Dm644 packaging/"$id.appdata.xml" "$share/metainfo/$id.appdata.xml"
    install -Dm644 packaging/x-winghex.xml "$share/mime/packages/x-winghex.xml"
    local icons="$share/icons/hicolor/scalable"
    install -Dm644 images/application.svg "$icons/apps/$id.svg"
    install -Dm644 shared/app-diff.svg "$icons/apps/$id.WingHexDiff.svg"
    install -Dm644 shared/app-script.svg "$icons/apps/$id.WingHexScript.svg"
    install -Dm644 images/project.svg "$icons/mimetypes/application-x-winghex.svg"

    install -Dm644 LICENSE "$share/licenses/$pkgname/LICENSE"
    for file in README.md README_en.md authorband.svg licenseband.svg screenshot.png Donate.jpg CONTRIBUTING.md CODE_OF_CONDUCT.md images/author.jpg images/application.svg; do
        install -Dm644 "$file" "$share/doc/$pkgname/$file"
    done
}
