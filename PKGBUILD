# Maintainer: munsternet <munsternet at ik dot me>
_pkgname=trackaudio
pkgname=trackaudio-git
pkgver=1.4.0.r14.gc73a6cb
pkgrel=1
pkgdesc="Next-generation cross-platform Audio-For-VATSIM ATC Client"
arch=(x86_64 aarch64)
url="https://github.com/pierr3/TrackAudio"
license=('GPL-3.0-or-later')
provides=("${_pkgname}")
conflicts=("${_pkgname}-bin")
depends=('gtk3' 'libnotify' 'nss' 'libxss' 'libxtst' 'xdg-utils' 'at-spi2-core'
         'util-linux-libs' 'libsecret' 'alsa-lib' 'dbus' 'expat' 'glib2' 'glibc'
         'libgcc' 'libstdc++' 'systemd-libs' 'libxt' 'hicolor-icon-theme')
# native build dependencies (vcpkg + SFML/libuiohook X11 headers)
makedepends=(
    gcc
    git
    cmake
    ninja
    pkgconf
    python
    autoconf
    autoconf-archive
    automake
    libtool
    curl
    nodejs-lts-krypton
    nodejs-cmake-js
    pnpm
    unzip
    zip
    libx11
    libxrandr
    libxcursor
    libxi
    libxinerama
    libxkbcommon-x11
    libxkbfile
    libutf8proc
    mesa)
options=(!debug)
source=(
	"$_pkgname::git+https://github.com/pierr3/TrackAudio.git#branch=main"
	'trackaudio.desktop'
)
b2sums=('SKIP'
  'e5d905932c031af328c3139cf225113cbdbb9abf0e0e00c6f58ffc1a78dbf3a21afb787c74768c3e18449b342a41f0117774db52b9f20229fd7fdd02b80a7b6e')

pkgver() {
  cd "$_pkgname"
  git describe --long --tags --abbrev=7 | sed 's/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
  cd "$_pkgname"
  # Use the submodule commits pinned upstream (same as upstream CI)
  git submodule update --init --recursive backend/vcpkg
  git submodule update --init --recursive backend/extern/afv-native
  git submodule update --init --recursive backend/extern/libuiohook

  # openal-soft >= 1.25 is C++20
  # Disable modules/scanning for that port only via overlay triplets (vcpkg
  # picks them up from VCPKG_OVERLAY_TRIPLETS).
  mkdir -p "$srcdir/vcpkg-triplets"
  local _triplet
  for _triplet in x64-linux arm64-linux; do
    {
      cat "backend/vcpkg/triplets/$_triplet.cmake"
      printf '\nif(PORT STREQUAL "openal-soft")\n'
      printf '  set(VCPKG_CMAKE_CONFIGURE_OPTIONS -DALSOFT_ENABLE_MODULES=OFF -DCMAKE_CXX_SCAN_FOR_MODULES=OFF)\n'
      printf 'endif()\n'
    } > "$srcdir/vcpkg-triplets/$_triplet.cmake"
  done
}

build() {
  cd "$_pkgname"
  # Build backend first
  export CMAKE_POLICY_VERSION_MINIMUM=3.5
  export VCPKG_OVERLAY_TRIPLETS="$srcdir/vcpkg-triplets"
  pnpm build:backend
  pnpm install

  # Put together with electron
  pnpm run build:unpack
}

package() {
  mkdir -p "$pkgdir/opt/TrackAudio"
  mkdir -p "$pkgdir/usr/bin"
  install -Dm644 trackaudio.desktop -t "$pkgdir/usr/share/applications/"
  install -Dm644 $_pkgname/build/icon.png "$pkgdir/usr/share/icons/hicolor/512x512/apps/$_pkgname.png"
  cp -r $_pkgname/dist/linux-unpacked/* "$pkgdir/opt/TrackAudio/"

  # make /usr/bin/trackaudio available
  binf="$pkgdir/usr/bin/$_pkgname"
  if [[ ! -e "$binf" ]] && [[ ! -f "$binf" ]] && [[ ! -L "$binf" ]]; then
    install -dm755 "$pkgdir/usr/bin"
    ln -s /opt/TrackAudio/$_pkgname "$binf"
  fi
}

