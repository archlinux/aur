# lito.lock
_wavsen_commit=2a810450ab10ff44945e0d8643643950517fcfd4
_vrento_commit=ff275e2a8b837ef15d80486fb3534b0cfda2c857
_vectext_commit=99e9ebf81f39199c979c61c2201beb991292e5bf
_vui_commit=9ff6133b5f0bf128b2eca1738c85e3b7c562b8b1

pkgname=open-wallpaper-engine
pkgver=0.4.2
pkgrel=1
pkgdesc="Open source scene renderer, mostly for linux."
arch=(x86_64)
url=https://github.com/waywallen/open-wallpaper-engine
license=(GPL-2.0-only)
depends=(libgcc libstdc++ glibc lz4 freetype2 ffmpeg vulkan-icd-loader libglvnd
         "waywallen>=0.6.1" cef glslang fontconfig quickjs-ng glfw wayland
         harfbuzz)
makedepends=(lito "cmake>4.3.1" ninja git "clang>=22" lld llvm eigen vulkan-headers
             waywallen-display openal)
optdepends=('openal: For Scene spatial audio')
options=(!lto)
source=("git+https://github.com/waywallen/open-wallpaper-engine.git#tag=v$pkgver"
        "git+https://github.com/hypengw/wavsen.git#commit=$_wavsen_commit"
        "git+https://github.com/vecren/vrento.git#commit=$_vrento_commit"
        "git+https://github.com/vecren/vectext.git#commit=$_vectext_commit"
        "git+https://github.com/vecren/vui.git#commit=$_vui_commit"
        "0001-lito-Use-system-cef.patch")
sha256sums=('49446ca620a3d99d4910106bbe8cd35f297064d57a1eaa31a57e84422e8495e5'
            '00afbef15bcb188c33d1c1758f7b8b3d018e3b8e8dc2336407e36f0915b805c0'
            'e387b135703bd610326653e1d2c3f53a89be152b6f9cf52c999b44b8051065b2'
            '030b1336fe97995e7284d3b325ef0f14d508ff6fb1dd48202e9bf5afa02e6f1b'
            'b4c5241c6b3c74fd4dd084c93917f405501aaad3362f9db0dac2dbbf5d3b2d8d'
            'd2670b5679973ce492adccbd3761066da6a147fb0d162c004cfb3f0b93210f91')

prepare() {
    cd "$srcdir/$pkgname"
    patch -Np1 -i ../0001-lito-Use-system-cef.patch
    mkdir -p .lito
    cat > .lito/config.toml <<EOF
[patch."https://github.com/hypengw/wavsen.git"]
path = "../wavsen"

[patch."https://github.com/vecren/vrento.git"]
path = "../vrento"

[patch."https://github.com/vecren/vectext.git"]
path = "../vectext"

[patch."https://github.com/vecren/vui.git"]
path = "../vui"

[tools.cmake.overrides.Eigen3]
source = "installed"

[tools.cmake.overrides.glslang]
source = "installed"

[tools.cmake.overrides.qjs]
source = "installed"

[tools.cmake.overrides.CEF]
source = "installed"
EOF
    lito fetch --all-features
}
build() {
    # https://github.com/llvm/llvm-project/issues/121709
    CXXFLAGS="${CXXFLAGS//-Wp,-D_FORTIFY_SOURCE=3/}"

    # /usr/src/cef/libcef_dll/ctocpp/ctocpp_ref_counted.h:136:26:
    # error: instantiation of variable 'CefCToCppRefCounted<CefBrowserCToCpp, CefBrowser, _cef_browser_t>::kWrapperType' required here, but no definition is available [-Werror,-Wundefined-var-template]
    # /build/open-wallpaper-engine/src/open-wallpaper-engine/viewer/VulkanBlitter.hpp:94:30:
    # error: private field 'frame_index_' is not used [-Werror,-Wunused-private-field]
    CXXFLAGS+=" -Wno-error=undefined-var-template -Wno-error=unused-private-field"

    lito -C "$pkgname" build --profile plain --use-env-flags \
        --features waywallen
}
package() {
    lito -C "$pkgname" install --profile plain --no-build --prefix="$pkgdir/usr" \
        --package owe-waywallen-plugin
}
