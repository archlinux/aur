# Maintainer: hiruocha <hiruocha[at]outlook[dot]com>
# Contributor: Small_Fox <smallfox0305@gmail.com>

pkgname=miacode
pkgver=2.1.0
pkgrel=1
pkgdesc="A Simai editor built for professional chart creators"
arch=('x86_64')
url="https://github.com/fanfaredash/MiaCode"
license=('GPL-3.0-only')
depends=(
    'ffmpeg'
    'libva'
    'qt6-base'
    'qt6-declarative'
    'qt6-multimedia'
    'libglvnd'
    'libgcc'
    'libstdc++'
    'hicolor-icon-theme'
)
makedepends=(
    'git'
    'cmake'
    'qt6-tools'
    'qt6-shadertools'
)
source=("${pkgname}::git+${url}.git#tag=${pkgver}"
        'git+https://github.com/imakris/ScintillaQuick.git'
        'disable-update-check.patch'
        'qt6.12-qvideoframe.patch')
sha256sums=('f8c36f419c926888adf0722aa5d6f3bc0f9d650fa39023e6742554c724449d2f'
            'SKIP'
            '14db8a53e29b67bda810d95f7e652b29cab535433c2ec840be4d7251831b13e4'
            'c3a065ad4761c799591ae806bf5588cd28b7922a827ad99491a9a3fe39d343dd')

prepare() {
    cd "${pkgname}"

    export SOURCE_DATE_EPOCH=$(git log -1 --format=%ct)

    patch -Np1 -i "${srcdir}/disable-update-check.patch"
    patch -Np1 -i "${srcdir}/qt6.12-qvideoframe.patch"

    git submodule init
    git config submodule.third_party/ScintillaQuick.url "${srcdir}/ScintillaQuick"
    git -c protocol.file.allow=always submodule update

    sed -i '1i#include <cstdint>' \
    third_party/ScintillaQuick/third_party/scintilla/include/ScintillaTypes.h

    # 临时解决方案：上游忘记改版本号
    sed -i 's/set(MIACODE_VERSION_PATCH "0")/set(MIACODE_VERSION_PATCH "1")/' \
    CMakeLists.txt

    cmake -S . -B build \
    -DCMAKE_BUILD_TYPE=Release \
    -DMIACODE_RELEASE_CHANNEL=release \
    -DCMAKE_CXX_FLAGS="$CPPFLAGS $CXXFLAGS" \
    -DCMAKE_EXE_LINKER_FLAGS="$LDFLAGS" \
    -DCMAKE_SHARED_LINKER_FLAGS="$LDFLAGS" \
    -DCMAKE_MODULE_LINKER_FLAGS="$LDFLAGS" \
    -DCMAKE_BUILD_WITH_INSTALL_RPATH=ON \
    -DCMAKE_INSTALL_RPATH='$ORIGIN'
}

build() {
    cd "${pkgname}"
    cmake --build build --target MiaCode --parallel 4
}

package() {

    install -Dm644 "${pkgname}/resources/icons/app.png" \
    "$pkgdir/usr/share/icons/hicolor/256x256/apps/MiaCode.png"

    install -Dm644 "${pkgname}/resources/icons/app.ico" \
    "$pkgdir/usr/share/icons/hicolor/256x256/apps/MiaCode.ico"

    cd "${pkgname}/build/"

    install -dm755 "$pkgdir/usr/lib/${pkgname}"
    cp -a bin/. "$pkgdir/usr/lib/${pkgname}/"

    install -dm755 "$pkgdir/usr/share/applications"

    cat > "$pkgdir/usr/share/applications/MiaCode.desktop" <<'EOF'
[Desktop Entry]
Name=MiaCode
Comment=MiaCode
Exec=/usr/lib/miacode/MiaCode
Icon=MiaCode
Terminal=false
Type=Application
Categories=Game;ArcadeGame;
EOF
}
