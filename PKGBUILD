# lito.lock
_luato_commit=54e82be9a191dda866eeb6809b5081ca3af67c89
_wavsen_commit=d1dadc03071c291fdc3b21b76ee51f4eb64d43a5
_vecgltf_commit=9eb0c20c6e95fb21f9b74f8c027e8e7abd349137
_vui_material3_commit=4570a089d319c449e8195ca91c515805ff10a214

pkgname=waywallen
pkgver=0.7.1
pkgrel=1
pkgdesc="Wallpaper Manager for Linux."
arch=(x86_64)
url=https://github.com/waywallen/waywallen
license=(MIT)
depends=(libgcc libstdc++ glibc ffmpeg mesa sqlite vulkan-icd-loader wayland libx11 libxcb libxext
         libxkbcommon libxrandr libxrender fontconfig harfbuzz freetype2 expat icu openssl glslang
         zstd lua)
makedepends=(git cmake cargo "lito>=0.8.21" "clang>=22" lld llvm vulkan-headers ninja protobuf)
optdepends=('waywallen-display: Required for layer-shell based compositors')
options=(!lto)
source=("git+https://github.com/waywallen/waywallen.git#tag=v$pkgver"
        "git+https://github.com/litocpp/luato.git#commit=$_luato_commit"
        "git+https://github.com/hypengw/wavsen.git#commit=$_wavsen_commit"
        "git+https://github.com/vecren/vecgltf.git#commit=$_vecgltf_commit"
        "git+https://github.com/vecren/vui-material3.git#commit=$_vui_material3_commit")
sha256sums=('9b8e5edc778faaf1722661b6953de0343d520a8768bc84bcca37fc9b06ab4b32'
            '5fb52d1018d8817b50efc42a3048eca51a09d9e8a16f5d3f88d01b8c680d7668'
            'de15ba828e2d2d2e5db773faf8294c7d4e097d31bcb846d05b2063bd1040db71'
            '24c2961b2ea8c0783c300cbd8df965451b2c3755f86d47710ac003f05b027b41'
            'a192f50f630852e2c81770b00b4cf0b8d424ac5522b86e56a8aceb32ab1d017f')

prepare() {
    cd "$pkgname"
    mkdir -p .lito
    cat > .lito/config.toml << EOF
[patch."https://github.com/litocpp/luato.git"]
path = "../luato"

[patch."https://github.com/hypengw/wavsen.git"]
path = "../wavsen"

[patch."https://github.com/vecren/vecgltf.git"]
path = "../vecgltf"

[patch."https://github.com/vecren/vui-material3.git"]
path = "../vui-material3"

EOF
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --target host-tuple
    lito fetch --all-features
}

build() {
    export RUSTUP_TOOLCHAIN=stable
    export LIBSQLITE3_SYS_USE_PKG_CONFIG=1
    export ZSTD_SYS_USE_PKG_CONFIG=1
    # Extra -sys creates cannot link to system:
    # mlua-sys: Not configurable
    
    # https://github.com/llvm/llvm-project/issues/121709
    CXXFLAGS="${CXXFLAGS//-Wp,-D_FORTIFY_SOURCE=3/}"

    # --icf=safe not supported by ld
    RUSTFLAGS+=" -C link-arg=-fuse-ld=lld"

    lito -C "$pkgname" build --profile plain --use-env-flags
}

package() {
    depends+=(hicolor-icon-theme)

    lito -C "$pkgname" install --profile plain --prefix "$pkgdir/usr" --no-build
    install -Dm644 "$pkgname/LICENSE" -t "$pkgdir/usr/share/licenses/$pkgname"
}
