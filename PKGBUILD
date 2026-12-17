# Maintainer: asyync1024 <asyync1024 at proton dot me>
# Maintainer: Vitalii Kuzhdin <vitaliikuzhdin at gmail dot com>

_reponame=godot
pkgname=${_reponame}32
pkgver=4.8
pkgrel=2
pkgdesc='Advanced cross-platform 2D and 3D game engine (32-bit)'
url='https://godotengine.org/'
license=('MIT')
arch=('x86_64')
makedepends=(
    'alsa-lib'
    'pulse-native-provider'
    'scons'
    'setconf'
    'yasm'
)
depends=(
    'ca-certificates'
    'lib32-brotli'
    'lib32-freetype2'
    'lib32-glslang' # AUR
    'lib32-graphite' # AUR
    'lib32-harfbuzz'
    'lib32-harfbuzz-icu'
    'lib32-icu'
    'lib32-libjpeg-turbo'
    'lib32-libglvnd'
    'lib32-libtheora' # AUR
    'lib32-libvorbis'
    'lib32-libwebp' # AUR
    'lib32-libwslay' # AUR
    'lib32-libxcursor'
    'lib32-libxi'
    'lib32-libxinerama'
    'lib32-libxrandr'
    'lib32-miniupnpc' # AUR
    'lib32-pcre2'
    'lib32-sdl3'
)
optdepends=('pipewire-alsa: for audio support'
            'pulse-native-provider: for audio support')
source=("${_reponame}-${pkgver}.tar.xz::https://github.com/godotengine/${_reponame}/releases/download/${pkgver}-stable/${_reponame}-${pkgver}-stable.tar.xz")
b2sums=('7410ebb06e3b2ec133c617426445f5e639abcb410297de26e05e4e3da1e498a746e81faf86913ac780294784c2ff3a30000c38cc238f5ee9085268f79e76f2c5')

prepare() {
    cd "$_reponame-$pkgver-stable"

    # Patch for miniupnpc
    sed -i 's/addr, 16/addr, 16, nullptr, 0/g' modules/upnp/upnp.cpp

    cd misc/dist/linux

    # Fix the MIME info, ref FS#77810
    sed -i 's,xmlns="https://specifications.freedesktop.org/shared-mime-info-spec",xmlns="http://www.freedesktop.org/standards/shared-mime-info",g' \
        org.godotengine.Godot.xml
}

build() {
    cd "$_reponame-$pkgver-stable"

    export BUILD_NAME=arch_linux
    #export PKG_CONFIG_PATH=/usr/lib/mbedtls3/pkgconfig${PKG_CONFIG_PATH:+:$PKG_CONFIG_PATH}

    export _godot_arch=x86_32 # Explicitly set 32-bit build.

    # Not unbundled (yet):
    #  mbedtls
    #  enet (contains no upstreamed IPv6 support)
    #  AUR: libwebm, rvo2
    #  recastnavigation, xatlas

    _args=(
        -j$(nproc --all)
        cflags="$CFLAGS -w"
        cxxflags="$CXXFLAGS -w"
        arch=$_godot_arch
        bits=32 # Ensure 32-bit binary.
        builtin_brotli=no
        builtin_certs=no
        builtin_clipper2=yes
        builtin_embree=yes # lib32-embree unavailable
        builtin_enet=yes
        builtin_freetype=no
        builtin_glslang=no
        builtin_graphite=no
        builtin_harfbuzz=no
        builtin_icu4c=no
        builtin_libjpeg_turbo=no
        builtin_libogg=no
        builtin_libpng=no
        builtin_libtheora=no
        builtin_libvorbis=no
        builtin_libwebp=no
        builtin_mbedtls=yes # lib32-mbedtls3 unavailable
        builtin_miniupnpc=no
        builtin_msdfgen=yes
        builtin_openxr=yes
        builtin_pcre2=no
        builtin_pcre2_with_jit=no
        builtin_recastnavigation=yes # lib32-recastnavigation unavailable
        builtin_rvo2_2d=yes
        builtin_rvo2_3d=yes
        builtin_sdl=no
        builtin_wslay=no
        builtin_xatlas=yes
        builtin_zlib=no
        builtin_zstd=no
        colored=yes
        debug_symbols=yes # Set to no for faster compilation & smaller binary.
        disable_exceptions=false
        platform=linuxbsd
        production=yes
        pulseaudio=yes
        system_certs_path='/etc/ssl/certs/ca-certificates.crt'
        target=editor
        use_llvm=no
        werror=no
    )

    # Regular build
    scons "${_args[@]}"
}

package() {
    cd "$_reponame-$pkgver-stable"

    install -Dm755 bin/godot.linuxbsd.editor.$_godot_arch "$pkgdir/usr/bin/godot32"

    install -Dm644 misc/logo/icon.png "$pkgdir/usr/share/icons/hicolor/256x256/$pkgname.png"
    install -Dm644 misc/logo/icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/$pkgname.svg"
    install -Dm644 misc/dist/linux/org.godotengine.Godot.desktop "$pkgdir/usr/share/applications/org.godotengine.Godot32.desktop"
    install -Dm644 misc/dist/linux/org.godotengine.Godot.appdata.xml "$pkgdir/usr/share/metainfo/org.godotengine.Godot32.appdata.xml"
    install -Dm644 misc/dist/linux/org.godotengine.Godot.xml "$pkgdir/usr/share/mime/packages/org.godotengine.Godot32.xml"

    # Patch upstream Godot.desktop
    sed -i \
        -e 's|Exec=godot|Exec=godot32|' \
        -e 's|Icon=godot|Icon=godot32|' \
        -e 's|Name=Godot Engine|Name=Godot Engine (32-bit)|' \
        "$pkgdir/usr/share/applications/org.godotengine.Godot32.desktop"

    install -Dm644 misc/dist/linux/godot.6 "$pkgdir/usr/share/man/man6/$pkgname.6"
    install -Dm644 LICENSE.txt "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
