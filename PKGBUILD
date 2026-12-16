# Contributor Alexander F. Rødseth <xyproto@archlinux.org>
# Contributor: loqs
# Contributor: Jorge Araya Navarro <jorgejavieran@yahoo.com.mx>
# Contributor: Cristian Porras <porrascristian@gmail.com>
# Contributor: Matthew Bentley <matthew@mtbentley.us>
# Contributor: HurricanePootis <hurricanepootis@protonmail.com>
# Contributor: Toolybird <toolybird at tuta dot io>

pkgname=godot-mono-export-templates-linux
pkgver=4.8
pkgrel=1
pkgdesc='Advanced cross-platform 2D and 3D game engine (Export template for linux target and mono support)'
url='https://godotengine.org/'
license=(MIT)
arch=(x86_64)
makedepends=(alsa-lib dotnet-sdk git pulse-native-provider scons setconf yasm)
depends=(brotli ca-certificates embree freetype2 glslang graphite harfbuzz harfbuzz-icu icu libglvnd libjpeg-turbo libspeechd libtheora
	 libvorbis libwebp libwslay libxcursor libxi libxinerama libxrandr mbedtls3 miniupnpc pcre2 recastnavigation sdl3)
#optdepends=('pipewire-alsa: for audio support'
#            'pulse-native-provider: for audio support')
source=("git+https://github.com/godotengine/godot#tag=$pkgver-stable")
b2sums=('1f27904009e2a9ff836d8e63c281c4ac45f5b9c27601cc0ecee9b638f18cce38617ec76dc0242840abad69a0169d525a4003a8f83baab9887b6aca9ba408d546')

prepare() {
  cd godot

  # Patch for miniupnpc
  sed -i 's/addr, 16/addr, 16, nullptr, 0/g' modules/upnp/upnp.cpp

  sed -i 's/env.Append(CCFLAGS=\["-msse4.2", "-mpopcnt"\])/pass/' SConstruct
  if grep -q -- '-msse4.2", "-mpopcnt' SConstruct; then return 1; fi

  cd misc/dist/linux

  # Prepare the Godot Mono desktop file
  cp -f org.godotengine.Godot.desktop org.godotengine.Godot-mono.desktop
  setconf org.godotengine.Godot-mono.desktop Exec godot-mono
  setconf org.godotengine.Godot-mono.desktop Icon godot-mono
  setconf org.godotengine.Godot-mono.desktop Name 'Godot Engine Mono'

  # Prepare the Godot Mono metainfo file
  cp -f org.godotengine.Godot.appdata.xml org.godotengine.Godot-mono.appdata.xml
  sed -i -e 's/org.godotengine.Godot/org.godotengine.Godot-mono/' \
    -e 's|<name>Godot Engine</name>|<name>Godot Engine Mono</name>|' \
    org.godotengine.Godot-mono.appdata.xml

  # MIME info fix, ref FS#77810
  sed -i 's,xmlns="https://specifications.freedesktop.org/shared-mime-info-spec",xmlns="http://www.freedesktop.org/standards/shared-mime-info",g' \
    org.godotengine.Godot.xml

  # Godot Mono MIME config
  cp -f org.godotengine.Godot.xml org.godotengine.Godot-mono.xml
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
    -j$(nproc --all)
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
    system_certs_path=/etc/ssl/certs/ca-certificates.crt
    target=editor
    use_llvm=no
    werror=no
  )

  # Mono build
  _args+=(module_mono_enabled=yes mono_glue=no)
  scons "${_args[@]}" target=template_debug
  scons "${_args[@]}" target=template_release
}

package(){
  cd godot

  install -Dm755 bin/godot.linuxbsd.template_debug.$_CARCH.mono \
    "$pkgdir/usr/share/godot/export_templates/$pkgver.stable.mono/linux_debug.$_CARCH"
  install -Dm755 bin/godot.linuxbsd.template_release.$_CARCH.mono \
    "$pkgdir/usr/share/godot/export_templates/$pkgver.stable.mono/linux_release.$_CARCH"
  #echo "$pkgver.stable.mono" > "$pkgdir/usr/share/godot-mono/export_templates/$pkgver/version.txt"
  install -Dm644 LICENSE.txt "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
