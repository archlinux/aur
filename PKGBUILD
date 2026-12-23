# Maintainer: Deon Spengler <deon@spengler.co.za>

# Both commits below are the submodule pins of the v$pkgver tag. Refresh them on
# every version bump:
#   git ls-remote is not enough; in a clone of the tag run
#   git ls-tree v$pkgver ggml third_party/c2pa-audio
_ggml_commit=b2c04a757044b418009c9ec7b36485429f0b714e
_c2pa_commit=e40329b83f16f67bb5ddc7bb13ae18de0a9376fc
pkgname=crispasr
pkgver=0.8.61
pkgrel=2
pkgdesc="Text-to-speech engine with a bundled ggml backend that has many ASR and TTS backends"
arch=('x86_64')
url="https://github.com/CrispStrobe/CrispASR"
license=('MIT')
depends=('glibc' 'gcc-libs' 'cblas' 'blas' 'opus' 'opusfile' 'opencore-amr'
         'libfdk-aac' 'lame' 'sentencepiece' 'abseil-cpp' 'vulkan-icd-loader')
makedepends=('cmake' 'shaderc' 'glslang' 'spirv-headers' 'vulkan-headers')
optdepends=('espeak-ng: phonemizer for the kokoro/piper TTS backends (loaded via dlopen)')
options=('!lto' '!debug')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
        "ggml-$_ggml_commit.tar.gz::https://github.com/CrispStrobe/ggml/archive/$_ggml_commit.tar.gz"
        "c2pa-audio-$_c2pa_commit.tar.gz::https://github.com/CrispStrobe/c2pa-audio/archive/$_c2pa_commit.tar.gz")
sha256sums=('1129f0c380785a79f131c7b921440506042a6533103c91beedbff7542492cba8'
            'de25b1f87372f4dddde1611425c50f837f435a9dac84a2743569e096168e566f'
            '6387e20dbbc34f46645f98a7b25d39ca7caf8aa44e8d0b7df5c6105194b1f952')

prepare() {
  # Both are git submodules and ship as empty directories in the release tarball.
  # ggml is CrispStrobe's fork (branch crispstrobe-ops); upstream/system ggml
  # lacks the ops this code calls, so it has to be the pinned commit.
  rmdir "CrispASR-$pkgver/ggml"
  mv "ggml-$_ggml_commit" "CrispASR-$pkgver/ggml"

  rmdir "CrispASR-$pkgver/third_party/c2pa-audio"
  mv "c2pa-audio-$_c2pa_commit" "CrispASR-$pkgver/third_party/c2pa-audio"
}

build() {
  # Arch's sentencepiece is built against the system abseil, and its headers
  # use absl::Status inline. Upstream links only libsentencepiece for the
  # irodori-tts backend, so abseil has to be added to the link line here.
  cmake -B build -S "CrispASR-$pkgver" \
    -DCMAKE_CXX_STANDARD_LIBRARIES="$(pkg-config --libs absl_status)" \
    -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DCMAKE_INSTALL_LIBDIR=lib \
    -DBUILD_SHARED_LIBS=OFF \
    -DCRISPASR_USE_SYSTEM_GGML=OFF \
    -DGGML_NATIVE=OFF \
    -DGGML_CCACHE=OFF \
    -DGGML_VULKAN=ON \
    -DCRISPASR_BUILD_TESTS=OFF \
    -DCRISPASR_BUILD_EXAMPLES=ON \
    -DCRISPASR_BUILD_SERVER=OFF \
    -Wno-dev
  cmake --build build
}

check() {
  ./build/bin/crispasr --help >/dev/null
  ./build/bin/crispasr-server --help >/dev/null
}

package() {
    install -Dm755 build/bin/crispasr "$pkgdir/usr/bin/crispasr"
    install -Dm644 "CrispASR-$pkgver"/LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
