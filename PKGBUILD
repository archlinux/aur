pkgname=patchy-image-editor-git
pkgver=1.60.r5033.g2aaafbe
pkgrel=1
pkgdesc="Open-source image editor focused on PSD compatibility (git version)"
arch=('x86_64')
url="https://github.com/SethRobinson/Patchy"
license=('MIT')
depends=(
  'glibc'
  'libgcc'
  'libglvnd'
  'libgomp'
  'libstdc++'
  'libxkbcommon'
  'qt6-base'
  'qt6-declarative'
  'qt6-imageformats'
  'qt6-svg'
  'qt6-webengine'
)
makedepends=(
  'cmake'
  'git'
  'ninja'
  'qt6-tools'
  'qt6-translations'
)
optdepends=(
  'alsa-utils: sound effects through ALSA'
  'gegl: GEGL filters'
  'kimageformats: additional image formats, including HEIC/HEIF'
  'libgphoto2: import from cameras'
  'libheif: HEIC/HEIF codec support'
  'libpulse: sound effects through PulseAudio or PipeWire'
  'pipewire: sound effects through PipeWire'
  'sane: import from scanners'
)
provides=("patchy-image-editor=${pkgver}")
conflicts=('patchy-image-editor' 'patchy-image-editor-bin')
options=('!debug')
source=('git+https://github.com/SethRobinson/Patchy.git#branch=main')
sha256sums=('SKIP')

pkgver() {
  cd Patchy

  local version
  version="$(sed -nE 's/^[[:space:]]*VERSION[[:space:]]+([0-9.]+).*$/\1/p' CMakeLists.txt | head -n1)"
  printf '%s.r%s.g%s' \
    "${version}" \
    "$(git rev-list --count HEAD)" \
    "$(git rev-parse --short=7 HEAD)"
}

prepare() {
  cd "Patchy"
  # Regular has an empty style key. Its index depends on the installed font weights.
  sed -i '/text_style_combo_->setItemText(0, tr("Regular"))/s/(0,/(text_style_combo_->findData(QString()),/' \
    src/ui/main_window_actions.cpp
  # Show the complete status text in each language during the translation check.
  sed -i '/^  show_window(window);/i\  window.setMinimumWidth(1800);' tests/ui/translation_runtime_tests.cpp
}

build() {
  cmake -S Patchy -B build -G Ninja \
    -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DCMAKE_SKIP_INSTALL_RPATH=ON \
    -DPATCHY_STORE_BUILD=ON \
    -DPATCHY_REQUIRE_PDF_IMPORT=ON \
    -DPATCHY_BUILD_TESTS=OFF
  cmake --build build
}

package() {
  DESTDIR="${pkgdir}" cmake --install build

  # The GEGL filters load libgegl from /usr/lib/patchy/gegl/lib and take the
  # module, extension and catalog folders beside it. Use the Arch packages.
  local gegldir="${pkgdir}/usr/lib/patchy/gegl"
  install -d "${gegldir}/lib" "${gegldir}/share"
  ln -s /usr/lib/libgegl-0.4.so.0 /usr/lib/gegl-0.4 /usr/lib/babl-0.1 "${gegldir}/lib/"
  ln -s /usr/share/locale "${gegldir}/share/locale"
  install -Dm644 Patchy/LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
