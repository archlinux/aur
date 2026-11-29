# Maintainer: Timur Bagautdinov <mr.bagautdinov14 at gmail dot com>

pkgname="voxelcore"
pkgver=0.33.0
pkgrel=1
pkgdesc="Minecraft-like game engine in C++ with OpenGL"
url="https://github.com/MihailRis/$pkgname"
license=("custom")
arch=('x86_64')
options=("lto" "strip" "!debug")
depends=("gcc-libs" "bash" "glibc" "libgcc" "libstdc++" "hicolor-icon-theme" "libglvnd" "zlib" "glfw" "glew" "glm" "libpng" "libvorbis" "openal" "luajit" "curl" "freetype2" "openssl")
makedepends=("cmake" "sed")
source=(
    "$pkgname::git+$url.git#tag=v$pkgver"
    "voxelcore.sh"
)
sha256sums=(
    "50908cb8ef884a2239327cb2c02d8ea2dd78b59d57a510529156dbb11912aae3"
    "b74faf05a669b42e743c39b62eb65078c86ae67beb06477901787a8cffd2c62c"
)

prepare() {
    cd "$srcdir/$pkgname"

    # Desktop file patching to run custom launch script that installed in system (check voxelcore.sh for more details)
    sed -i 's|Exec=VoxelCore|Exec=voxelcore|' "$srcdir/$pkgname/dev/VoxelCore.desktop"
}

build() {
    # Build voxelcore
    cd "$srcdir/$pkgname"
    mkdir -p build
    cmake -DCMAKE_BUILD_TYPE=Release -S . -B ./build
    cmake --build build -j$(nproc)
}

check() {
    cd "$srcdir/$pkgname/build/vctest"

    "$srcdir/$pkgname/build/vctest/vctest" \
        --exe "$srcdir/$pkgname/build/VoxelCore" \
        --res "$srcdir/$pkgname/build/res" \
        --tests "$srcdir/$pkgname/dev/tests"
}

package() {
    install -d "$pkgdir/usr/bin/"
    install -d "$pkgdir/usr/share/VoxelCore/res"
    install -d "$pkgdir/usr/share/applications/"
    install -d "$pkgdir/usr/share/icons/hicolor/128x128/apps/"

    # Icon
    install -m 644 "$srcdir/$pkgname/dev/VoxelCore.png" "$pkgdir/usr/share/icons/hicolor/128x128/apps/VoxelCore.png"

    # Game binary & launcher
    install -m 755 "$srcdir/$pkgname/build/VoxelCore" "$pkgdir/usr/bin/VoxelCore"
    install -m 755 "$srcdir/voxelcore.sh" "$pkgdir/usr/bin/voxelcore"

    # Game res
    cp -r "$srcdir/$pkgname/build/res/"* "$pkgdir/usr/share/VoxelCore/res"

    # Desktop file
    install -m 644 "$srcdir/$pkgname/dev/VoxelCore.desktop" "$pkgdir/usr/share/applications/VoxelCore.desktop"
}
