# Maintainer: PASRC <pasrc at proton dot me>

pkgname=chimera-tas
_tag=nightly-2027-01-02
pkgver=20270102
pkgrel=1
pkgdesc="Modular frontend for creating tool-assisted speedruns (TAS)"
arch=('x86_64' 'aarch64')
url="https://github.com/ToolAssisted-run/chimera"
# Chimera and miniBox, and the cJSON, miniz and glad they are built with
license=('MIT')
depends=(
  'bash'
  'glibc'
  'hicolor-icon-theme'
  'libgcc'
  'libglvnd'
  'libstdc++'
  'lua54'
  'openal'
  'qt6-base'
  'qt6-declarative'
  'sdl3'
  'zstd'
)
makedepends=(
  'git'
  'meson'
  'ninja'
  'patchelf'
  'python'
)
optdepends=(
  'ffmpeg: Encode Video (File > Encode Video)'
  'libusb: more gamepads, such as the GameCube adapter'
)
# Chimera keeps its settings, cores and firmware beside the program, so
# /opt/chimera-tas is left writable by everyone (see package()).
install=chimera-tas.install
source=(
  "chimera::git+https://github.com/ToolAssisted-run/chimera.git#tag=${_tag}"
  "chimera-minibox::git+https://github.com/ToolAssisted-run/chimera-common-minibox.git"
  "chimera-tas.sh"
  "chimera-tas.desktop"
)
sha256sums=('SKIP'
            'SKIP'
            '069fa8ced2e67c0caac67555a781c1b446d06ee3539c41839dd2e510a44f0e17'
            '1579d9576dac149f459b4b8174393a4a60171150f1ce6ddacfd5aa977382e40b')

_opt=/opt/chimera-tas

prepare() {
  cd chimera
  # miniBox alone: the other libraries are the system's (-Dsystem_libraries)
  git submodule init extern/chimera-common-minibox
  git config submodule.extern/chimera-common-minibox.url "$srcdir/chimera-minibox"
  git -c protocol.file.allow=always submodule update extern/chimera-common-minibox
}

build() {
  cd chimera
  arch-meson build \
    --prefix "$srcdir/stage" \
    --libdir dll \
    --buildtype release \
    -Dqt_ui=enabled \
    -Db_lto=false \
    -Dsystem_libraries=lua,openal,sdl3,zstd
  # what is installed, not the tests, which take longer than all of it
  meson compile -C build \
    ./source/ui/chimera:executable chimera-run chimera-mcp miniboxhost
  meson install -C build --no-rebuild
}

package() {
  cd chimera
  local dll="$srcdir/stage/dll"
  local dest="$pkgdir$_opt"

  # The layout of upstream's Linux bundle (tools/stage-qt-linux.py), minus the
  # Qt it bundles: the system's Qt is used instead.
  install -dm755 "$dest"/{lib,bin}
  install -m755 "$dll/chimera" "$dest/chimera"
  install -m755 "$dll/chimera-run" "$dll/chimera-mcp" "$dest/bin/"
  local f
  for f in "$dll"/*.so*; do
    install -m755 "$f" "$dest/lib/"
  done
  cp -r --no-preserve=ownership "$dll/languages" "$dest/lib/languages"

  # each program finds Chimera's libraries in lib/
  patchelf --set-rpath '$ORIGIN/lib' "$dest/chimera"
  patchelf --set-rpath '$ORIGIN/../lib' "$dest"/bin/chimera-run "$dest"/bin/chimera-mcp
  for f in "$dest"/lib/*.so*; do
    patchelf --set-rpath '$ORIGIN' "$f"
  done

  # Encode Video looks for bin/ffmpeg beside the program
  ln -s /usr/bin/ffmpeg "$dest/bin/ffmpeg"

  install -dm755 "$dest/themes"
  install -m644 themes/*.chimeraTheme.json "$dest/themes/"
  install -dm755 "$dest/cores"
  install -m644 tools/cores-README.txt "$dest/cores/README.txt"

  # writable by users: settings, cores, firmware and Config > Paths folders
  # live here
  chmod 777 "$dest" "$dest/cores"

  install -Dm755 "$srcdir/chimera-tas.sh" "$pkgdir/usr/bin/chimera-tas"
  install -Dm644 "$srcdir/chimera-tas.desktop" "$pkgdir/usr/share/applications/chimera-tas.desktop"
  install -Dm644 docs/Chimera.icon/Assets/icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/chimera-tas.svg"

  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 NOTICE "$pkgdir/usr/share/licenses/$pkgname/NOTICE"

  # the bundled libraries' own licences
  local lic="$pkgdir/usr/share/licenses/$pkgname"
  install -Dm644 extern/chimera-common-minibox/LICENSE "$lic/minibox-LICENSE"
  install -Dm644 extern/cjson/LICENSE "$lic/cjson-LICENSE"
  install -Dm644 extern/miniz/LICENSE "$lic/miniz-LICENSE"
  install -Dm644 extern/glad/LICENSE "$lic/glad-LICENSE"
}
