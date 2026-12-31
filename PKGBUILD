# Maintainer: TheElevatedOne <adam.mlady@elevated.red>

pkgname=obs-studio-bin
_pkgname=obs-studio
pkgver=33.1.0
pkgrel=1
# Ubuntu version the official .deb is built for
_ubuntu=26.04
# The .deb needs the FFmpeg of that Ubuntu version (8.x), Arch has a newer one. These are the shared
# libraries of BtbN's builds: they bring their codecs along. Builds from the end of a month stay online.
_ffmpeg=n8.1.3-1018-g945159fc5b
_ffmpegbuild=2026-11-30-12-45
# The obs program of the .deb does not start with Arch's Qt, which is built with no_direct_extern_access,
# and crashes with the Qt of qt.io. It needs the Qt of that Ubuntu version, which needs its ICU.
_qtdebs=(
  libqt6{core6t64,dbus6,gui6,network6,opengl6,waylandclient6,widgets6,wlshellintegration6,xml6}_6.10.2+dfsg-7_amd64.deb
  {libqt6svg6,qt6-svg-plugins}_6.10.2-2_amd64.deb
  libicu78_78.2-2ubuntu1_amd64.deb
  qt6-xdgdesktopportal-platformtheme_6.10.2+dfsg-7_amd64.deb
)
pkgdesc='Live streaming and recording, official build with Twitch and YouTube account linking (prebuilt)'
arch=('x86_64')
url='https://obsproject.com'
license=(
  'GPL-2.0-or-later' # OBS Studio
  'GPL-3.0-or-later' # FFmpeg, as BtbN builds it
  'LGPL-3.0-only'    # Qt
  'BSD-3-Clause'     # CEF
  'Unicode-3.0'      # ICU
)
depends=(
  'alsa-lib'
  'at-spi2-core'
  'brotli'
  'curl'
  'dbus'
  'double-conversion'
  'expat'
  'fontconfig'
  'freetype2'
  'glib2'
  'glibc'
  'harfbuzz'
  'hicolor-icon-theme'
  'jansson'
  'krb5'
  'libb2'
  'libcups'
  'libdrm'
  'libgcc'
  'libglvnd'
  'libice'
  'libjpeg-turbo'
  'libpipewire'
  'libpng'
  'libproxy'
  'libpulse'
  'librist'
  'libsm'
  'libstdc++'
  'libva'
  'libvpl'
  'libx11'
  'libxcb'
  'libxcomposite'
  'libxdamage'
  'libxext'
  'libxfixes'
  'libxkbcommon'
  'libxkbcommon-x11'
  'libxrandr'
  'luajit'
  'mbedtls3'
  'md4c'
  'mesa'
  'nspr'
  'nss'
  'openssl' # loaded by Qt while it runs
  'pciutils'
  'pcre2'
  # obs itself is linked to libpython3.14.so and does not start with another version
  'python>=3.14'
  'python<3.15'
  'qrcodegencpp-cmake'
  'speexdsp'
  'srt'
  'systemd-libs'
  'util-linux-libs'
  'v4l-utils'
  'wayland'
  'x264'
  'xcb-util-cursor'
  'xcb-util-image'
  'xcb-util-keysyms'
  'xcb-util-renderutil'
  'xcb-util-wm'
  'zlib'
  'zstd'
)
makedepends=('patchelf')
optdepends=(
  'intel-media-driver: hardware encoding for recent Intel GPUs'
  'libva-intel-driver: hardware encoding for older Intel GPUs'
  'nvidia-utils: hardware encoding for NVIDIA GPUs'
  'v4l2loopback-dkms: virtual camera'
  'libvlc: VLC video source'
  'vpl-gpu-rt: Quick Sync encoding for recent Intel GPUs'
  'xdg-desktop-portal-impl: window and screen capture on Wayland'
)
provides=(
  "$_pkgname=$pkgver"
  "$_pkgname-plugin-browser=$pkgver"
)
conflicts=(
  "$_pkgname"
  "$_pkgname-plugin-browser"
)
options=('!strip' '!debug') # already stripped
_ffmpegdir=ffmpeg-$_ffmpeg-linux64-gpl-shared-${_ffmpeg:1:3}
_qtlib=qt/usr/lib/x86_64-linux-gnu
_cef=beb005138a9d6b7a603bbd6cc28ccaf6e119918c
source=(
  "https://github.com/obsproject/obs-studio/releases/download/$pkgver/OBS-Studio-$pkgver-Ubuntu-$_ubuntu-x86_64.deb"
  "https://github.com/BtbN/FFmpeg-Builds/releases/download/autobuild-$_ffmpegbuild/$_ffmpegdir.tar.xz"
  "${_qtdebs[@]/#/https://launchpad.net/ubuntu/+archive/primary/+files/}"
  "LICENSE.cef-${_cef::7}::https://raw.githubusercontent.com/chromiumembedded/cef/$_cef/LICENSE.txt"
)
noextract=("${_qtdebs[@]}")
sha256sums=('39f6de18a2729d8b38f4a61ca764091aadeb482b75d23c8b7922bc949e6f7b7a'
            'e74164b65c9ea1487ace76af2c1ff7b3b1476bd4d62bd584b0fd986e0a8f3222'
            '0d23c34db65e658caea593fc4eab396f0870d3251fc2d2b65bfd17b7538f6b67'
            '1865a1d9953a91a9eeacfbfb77d6f493f814e08ba055bb35523596df678e5e74'
            'b78a30448460549c98b682c22ca3b1bfa9afc58774d06f1fb83cfdbdb7e5c972'
            '8acd1b4a3e6815c9e47fa00f6abeb91cda60c596405822e62a18678f4118e77b'
            '17f0321ba10003744578b0e00442863f8b02f4204b5eb923414ef60040d90c6f'
            'b99fcd24d522b3fc02eafef4eccd52aca590df018669d580d0a21006a2347665'
            '78a969e971379eb95cc39582ef731ee534976d54ac155b9d2b5240671217163d'
            'fd84a723a9ac52048304f10ced45a22cd1c656357440069b450944c9029fde24'
            '073618699a6d75ab58fd8f50bab8f58d263acb58d1c6316988d4c6ec3c53d8ef'
            '925c5008c85ffb3f313c43defd82ea1e041d0d457aa77dbe630f9b87bc7d58ba'
            'c6b956f3c6926d08cbada5811096bc77f406ad29e99011b0d8d61c2bd8cb00fa'
            'c8b97930f9e365d6d00978144b468ac8397ef07d2fb2c453869f05fc3a98c4ca'
            'd6a5106fe15f37e1e63c06fdccbc446640da5578e6dd150d04263bca9d636537'
            '058c3827ffb827ff3edda471ae7e1bb1d1aa5931985f0126043ccd33409e792f')

# _repath FILE OLD NEW: replaces a path that is compiled in. The // in the new one is filled up with slashes
# to the same length, so that nothing in the file moves.
_repath() {
  local new fill
  if ! grep -qaP "$2" "$1"; then
    echo "$1 has no $2 in it any more" >&2
    return 1
  fi
  fill=$(printf '%*s' $((${#2} - ${#3})) '' | tr ' ' /)
  new=${3/\/\//\/\/$fill}
  sed -i "s|$2|$new|g" "$1"
}

prepare() {
  local file needed rpath

  bsdtar -xf data.tar.*
  mkdir -p qt
  for file in "${_qtdebs[@]}"; do
    bsdtar -xOf "$file" 'data.tar*' | bsdtar -xf - -C qt
  done

  cd usr/local

  # The .deb installs to /usr/local/lib/x86_64-linux-gnu
  mv lib/x86_64-linux-gnu/* lib/
  rmdir lib/x86_64-linux-gnu

  _repath bin/obs /usr/local/lib/x86_64-linux-gnu/obs- /usr//lib/obs-
  _repath bin/obs /usr/local/share/obs/ /usr//share/obs/
  _repath bin/obs '/usr/local/\x00' '/usr//\x00'
  _repath "$(realpath lib/libobs.so)" lib/x86_64-linux-gnu/obs- lib//obs-
  _repath "$(realpath lib/libobs.so)" /usr/local/share/obs/ /usr//share/obs/
  _repath "$(realpath lib/libobs-scripting.so)" lib/x86_64-linux-gnu/obs- lib//obs-
  _repath "$(realpath "$srcdir/$_qtlib/libQt6Core.so.6")" lib/x86_64-linux-gnu/qt6/plugins lib//$_pkgname/qt/plugins
  if grep -rlE '/usr/local/(lib/x86_64|share/obs)|lib/x86_64-linux-gnu/obs-' bin lib; then
    echo 'These files still point to the folders of Ubuntu' >&2
    return 1
  fi

  # One folder less between these files and the prefix
  sed -i 's|/lib/x86_64-linux-gnu/|/lib/|g' lib/cmake/*/*Targets*.cmake
  sed -i '0,/^get_filename_component(_IMPORT_PREFIX "${_IMPORT_PREFIX}" PATH)$/{//d}' lib/cmake/*/*Targets.cmake
  sed -i 's|^prefix=/usr/local$|prefix=/usr|' lib/pkgconfig/*.pc

  # Everything that uses FFmpeg or Qt has to find the bundled one
  while IFS= read -r file; do
    needed=$(patchelf --print-needed "$file" 2>/dev/null) || continue
    rpath=$(patchelf --print-rpath "$file")
    [[ $needed =~ lib(av|sw)[a-z]+\.so ]] && rpath+=":/usr/lib/$_pkgname/ffmpeg"
    [[ $needed == *libQt6* ]] && rpath+=":/usr/lib/$_pkgname/qt"
    patchelf --set-rpath "${rpath#:}" "$file"
  done < <(find bin lib -type f \( -path 'bin/*' -o -name '*.so*' \) ! -name libcef.so)
  cd "$srcdir"
  find "$_ffmpegdir/lib" "$_qtlib" -maxdepth 1 -type f -name '*.so.*' -exec patchelf --set-rpath '$ORIGIN' {} \;
  find "$_qtlib/qt6/plugins" -name '*.so' -exec patchelf --set-rpath '$ORIGIN/../..' {} \;

  find usr/local/lib "$_ffmpegdir/lib" "$_qtlib" -type f -name '*.so*' -exec chmod 755 {} +
}

check() {
  local file missing
  export LD_LIBRARY_PATH="$srcdir/usr/local/lib:$srcdir/$_ffmpegdir/lib:$srcdir/$_qtlib"

  # Finds libraries that have become too new or too old for the .deb
  while IFS= read -r file; do
    if missing=$(ldd -r "$file" 2>&1 | grep -E 'not found|undefined symbol|error'); then
      printf '%s:\n%s\n' "$file" "$missing" >&2
      return 1
    fi
  done < <(find usr/local/bin usr/local/lib "$_qtlib"/qt6/plugins/{platforms/libq{wayland,xcb}.so,tls,wayland-*} \
    -type f \( -path '*/bin/*' -o -name '*.so*' \))
  usr/local/bin/obs --version
}

package() {
  local dir="$pkgdir/usr/lib/$_pkgname" file

  install -d "$dir"/{ffmpeg,qt/plugins}
  cp -a usr/local/* "$pkgdir/usr/"
  cp -a "$_ffmpegdir"/lib/lib*.so.* "$dir/ffmpeg/"
  cp -a "$_qtlib"/libQt6{Core,DBus,Gui,Network,OpenGL,Svg,WaylandClient,Widgets,WlShellIntegration,XcbQpa,Xml}.so.* \
    "$_qtlib"/libicu{data,i18n,uc}.so.* "$dir/qt/"
  cp -a "$_qtlib"/qt6/plugins/{iconengines,imageformats,platforminputcontexts,platformthemes,tls,wayland-*,xcbglintegrations} \
    "$dir/qt/plugins/"
  install -Dm755 "$_qtlib"/qt6/plugins/platforms/libq{offscreen,wayland,xcb}.so -t "$dir/qt/plugins/platforms"

  for file in qt/usr/share/doc/{libicu78,libqt6core6t64,libqt6svg6}/copyright; do
    install -Dm644 "$file" "$pkgdir/usr/share/licenses/$pkgname/LICENSE.$(basename "${file%/*}")"
  done
  install -Dm644 "$_ffmpegdir/LICENSE.txt" "$pkgdir/usr/share/licenses/$pkgname/LICENSE.ffmpeg"
  install -Dm644 "LICENSE.cef-${_cef::7}" "$pkgdir/usr/share/licenses/$pkgname/LICENSE.cef"
}
