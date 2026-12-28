# Maintainer: kekmacska

pkgname=linwood-butterfly-git
pkgbase=linwood-butterfly-git
pkgver=2.6.0_rc.1_196_gitae815029c6
pkgrel=1
pkgdesc="Development build of Linwood Butterfly, a Flutter-based endless canvas note-taking app"
arch=('x86_64')
url="https://github.com/LinwoodDev/Butterfly"
license=('AGPL-3.0')
provides=('butterfly')
conflicts=('butterfly-bin')
options=('strip')
depends=(
  gtk3
  pango
  cairo
  gdk-pixbuf2
  harfbuzz
  glib2
  zlib
  at-spi2-core
  libsecret
)
makedepends=(
  git
  flutter
  svgo
  oxipng
)

source=('git+https://github.com/LinwoodDev/Butterfly.git')
sha256sums=('SKIP')

pkgver() {
  cd "$srcdir/Butterfly"
  local version
  version=$(grep '^version:' app/pubspec.yaml | cut -d ' ' -f2)

  # Escape illegal characters for pkgver
  version="${version//-/_}"
  version="${version//+/_}"

  printf "${version}_git$(git rev-parse --short HEAD)"
}

prepare(){
  cd "$srcdir/Butterfly"
  svgo . -r --multipass
  oxipng -o max -r -p -s -v -t 4 --timeout 150 ./app/{images,lib,linux,templates,test}
}

build() {
  cd "$srcdir/Butterfly"

  # Build Flutter release
  cd app
  flutter clean
  flutter pub get

  BASE_CFLAGS="-O3 -march=native -mtune=native \
  -falign-functions=32 -falign-loops=32 \
  -fno-math-errno -fno-trapping-math \
  -fno-semantic-interposition \
  -fomit-frame-pointer -fno-plt \
  -pipe -flto -Wall -Wno-unused \
  -fstrict-aliasing -fno-rtti \
  -fmerge-all-constants -ffunction-sections \
  -fdata-sections -fvisibility=hidden \
  -ftrivial-auto-var-init=zero \
  -fstack-protector-strong -fstack-clash-protection -fcf-protection \
  -fstrict-flex-arrays=3 \
  -Wp,-D_FORTIFY_SOURCE=3"

  # C++ flags
  BASE_CXXFLAGS="$BASE_CFLAGS"

  # Complete linker hardening
  BASE_LDFLAGS="-Wl,--icf=safe -Wl,--gc-sections -Wl,-O3 -Wl,-z,relro -Wl,-z,now -Wl,-z,noexecstack -Wl,-z,separate-code -flto -fno-plt"

  # Clang-only flags
  CLANG_EXTRA_CFLAGS="-fstrict-vtable-pointers -fno-asynchronous-unwind-tables"
  CLANG_EXTRA_CXXFLAGS="-fstrict-vtable-pointers"
  CLANG_EXTRA_LDFLAGS="-fuse-ld=lld"

  # Detect compiler
  if command -v clang >/dev/null 2>&1; then
      export CC=clang
      export CXX=clang++
      export AR=llvm-ar
      export RANLIB=llvm-ranlib
      export CFLAGS="$BASE_CFLAGS $CLANG_EXTRA_CFLAGS"
      export CXXFLAGS="$BASE_CXXFLAGS $CLANG_EXTRA_CXXFLAGS"
      export LDFLAGS="$BASE_LDFLAGS $CLANG_EXTRA_LDFLAGS"
  else
      export CC=gcc
      export CXX=g++
      export CFLAGS="$BASE_CFLAGS"
      export CXXFLAGS="$BASE_CXXFLAGS"
      export LDFLAGS="$BASE_LDFLAGS"
  fi

  flutter build linux --release \
    -DCMAKE_C_COMPILER="$CC" \
    -DCMAKE_CXX_COMPILER="$CXX" \
    -DCMAKE_C_FLAGS="$CFLAGS" \
    -DCMAKE_CXX_FLAGS="$CXXFLAGS" \
    -DCMAKE_EXE_LINKER_FLAGS="$LDFLAGS" \
    -DCMAKE_SHARED_LINKER_FLAGS="$LDFLAGS"
}

package() {
  local _src="$srcdir/Butterfly"
  local _bundle="$_src/app/build/linux/x64/release/bundle"
  local _libdir="/usr/lib/butterfly"
  local _bindir="/usr/bin"

  # Strip debug symbols
  strip "${_bundle}/butterfly" || true
  strip "${_bundle}/lib/"* || true

  # Create target directories
  install -dm755 "${pkgdir}${_libdir}"
  install -dm755 "${pkgdir}${_bindir}"

  # Copy entire bundle to libdir
  cp -a "${_bundle}/." "${pkgdir}${_libdir}/"

  # Symlink binary into /usr/bin
  ln -s "../lib/butterfly/butterfly" "${pkgdir}${_bindir}/butterfly"

  # Install icon
  install -Dm644 \
    "${_src}/app/build/flutter_assets/images/logo.svg" \
    "${pkgdir}/usr/share/icons/hicolor/scalable/apps/butterfly.svg"

install -Dm644 /dev/stdin "${pkgdir}/usr/share/applications/butterfly.desktop" <<'EOF'
[Desktop Entry]
Type=Application
Name=Butterfly
Comment=Endless canvas note-taking app
Exec=butterfly
Icon=butterfly
Categories=Utility;
StartupNotify=true
EOF
}
