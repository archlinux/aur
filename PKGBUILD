# Maintainer: Alexander F. Rødseth <xyproto@archlinux.org>
# Contributor: loqs
# Contributor: Jorge Araya Navarro <jorgejavieran@yahoo.com.mx>
# Contributor: Cristian Porras <porrascristian@gmail.com>
# Contributor: Matthew Bentley <matthew@mtbentley.us>
# Contributor: HurricanePootis <hurricanepootis@protonmail.com>
# Contributor: Toolybird <toolybird at tuta dot io>

pkgbase=godot-double
pkgname=(godot-double godot-double-mono)
pkgver=4.8
pkgrel=1
pkgdesc='Advanced cross-platform 2D and 3D game engine (double-precision build)'
url='https://godotengine.org/'
license=(MIT)
arch=(x86_64)
options=(!lto)
makedepends=(alsa-lib dotnet-sdk git pulse-native-provider scons setconf yasm)
depends=(brotli ca-certificates embree freetype2 glslang graphite harfbuzz harfbuzz-icu icu libglvnd libjpeg-turbo libspeechd libtheora
	 libvorbis libwebp libwslay libxcursor libxi libxinerama libxrandr mbedtls3 miniupnpc pcre2 recastnavigation sdl3)
optdepends=('pipewire-alsa: for audio support'
            'pulse-native-provider: for audio support')
source=("godot::git+https://github.com/godotengine/godot#tag=$pkgver-stable")
b2sums=('1f27904009e2a9ff836d8e63c281c4ac45f5b9c27601cc0ecee9b638f18cce38617ec76dc0242840abad69a0169d525a4003a8f83baab9887b6aca9ba408d546')


prepare() {
  cd godot

  # Patch for miniupnpc
  sed -i 's/addr, 16/addr, 16, nullptr, 0/g' modules/upnp/upnp.cpp

  cd misc/dist/linux

  cp -f org.godotengine.Godot.desktop org.godotengine.Godot-Double.desktop
  setconf org.godotengine.Godot-Double.desktop Exec godot-double
  setconf org.godotengine.Godot-Double.desktop Icon godot-double.svg
  setconf org.godotengine.Godot-Double.desktop Name 'Godot Engine (Double Precision)'

  sed -i 's,xmlns="https://specifications.freedesktop.org/shared-mime-info-spec",xmlns="http://www.freedesktop.org/standards/shared-mime-info",g' \
    org.godotengine.Godot.xml
  cp -f org.godotengine.Godot.xml org.godotengine.Godot-Double.xml

  cp -f org.godotengine.Godot.desktop org.godotengine.Godot-Double-mono.desktop
  setconf org.godotengine.Godot-Double-mono.desktop Exec godot-double-mono
  setconf org.godotengine.Godot-Double-mono.desktop Icon godot-double-mono.svg
  setconf org.godotengine.Godot-Double-mono.desktop Name 'Godot Engine Mono (Double Precision)'

  cp -f org.godotengine.Godot.xml org.godotengine.Godot-Double-mono.xml
}

case $CARCH in
  x86_64*) _CARCH=x86_64;;
  aarch64) _CARCH=arm64;;
esac

build() {
  cd godot

  export BUILD_NAME=arch_linux
  export PKG_CONFIG_PATH=/usr/lib/mbedtls3/pkgconfig${PKG_CONFIG_PATH:+:$PKG_CONFIG_PATH}

  # Not unbundled (yet):
  #  enet (contains no upstreamed IPv6 support)
  #  AUR: libwebm, rvo2
  #  xatlas

  _args=(
    -j"${GDOPS_SCONS_JOBS:-$(nproc --all)}"
    cflags="$CFLAGS -w"
    cxxflags="$CXXFLAGS -w"
    arch=$_CARCH
    builtin_brotli=no
    builtin_certs=no
    builtin_clipper2=yes
    builtin_embree=no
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
    builtin_mbedtls=no
    builtin_miniupnpc=no
    builtin_msdfgen=yes
    builtin_openxr=yes
    builtin_pcre2=no
    builtin_pcre2_with_jit=no
    builtin_recastnavigation=no
    builtin_rvo2_2d=yes
    builtin_rvo2_3d=yes
    builtin_sdl=no
    builtin_wslay=no
    builtin_xatlas=yes
    builtin_zlib=no
    builtin_zstd=no
    colored=yes
    debug_symbols=yes
    disable_exceptions=false
    platform=linuxbsd
    production=yes
    pulseaudio=yes
    precision=double
    system_certs_path=/etc/ssl/certs/ca-certificates.crt
    target=editor
    use_llvm=no
    werror=no
  )

  # Regular build
  scons "${_args[@]}"

  # Mono build
  _args+=(module_mono_enabled=yes mono_glue=no)
  scons "${_args[@]}"

  bin/godot.linuxbsd.editor.double.$_CARCH.mono --headless --generate-mono-glue modules/mono/glue
  modules/mono/build_scripts/build_assemblies.py --godot-output-dir=./bin --godot-platform=linuxbsd --precision=double
}

package_godot-double() {
  cd godot

  install -Dm755 bin/godot.linuxbsd.editor.double.$_CARCH "$pkgdir/usr/bin/godot-double"

  install -Dm644 misc/logo/icon.svg "$pkgdir/usr/share/pixmaps/$pkgname.svg"
  install -Dm644 misc/dist/linux/org.godotengine.Godot-Double.desktop "$pkgdir/usr/share/applications/org.godotengine.Godot-Double.desktop"
  install -Dm644 misc/dist/linux/org.godotengine.Godot-Double.xml "$pkgdir/usr/share/mime/packages/org.godotengine.Godot-Double.xml"

  install -Dm644 misc/dist/linux/godot.6 "$pkgdir/usr/share/man/man6/$pkgname.6"
  install -Dm644 LICENSE.txt "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}

package_godot-double-mono() {
  depends+=(dotnet-sdk-8.0)

  cd godot

  install -Dm755 bin/godot.linuxbsd.editor.double.$_CARCH.mono "$pkgdir/usr/lib/$pkgname/godot.linuxbsd.editor.double.$_CARCH.mono"

  cp -a bin/GodotSharp "$pkgdir/usr/lib/$pkgname/"
  install -d "$pkgdir/usr/bin"
  ln -s /usr/lib/$pkgname/godot.linuxbsd.editor.double.$_CARCH.mono "$pkgdir/usr/bin/$pkgname"

  install -Dm644 misc/logo/icon.svg "$pkgdir/usr/share/pixmaps/$pkgname.svg"
  install -Dm644 misc/dist/linux/org.godotengine.Godot-Double-mono.desktop "$pkgdir/usr/share/applications/org.godotengine.Godot-Double-mono.desktop"
  install -Dm644 misc/dist/linux/org.godotengine.Godot-Double-mono.xml "$pkgdir/usr/share/mime/packages/org.godotengine.Godot-Double-mono.xml"

  install -Dm644 misc/dist/linux/godot.6 "$pkgdir/usr/share/man/man6/$pkgname.6"
  install -Dm644 LICENSE.txt "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
