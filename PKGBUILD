# Maintainer: Dory <dory@dory.moe>

pkgname=crispasr-git
_pkgname=CrispASR
pkgver=0.8.59.r1.g54f973f
pkgrel=1
pkgdesc="Multi-backend C++/ggml ASR and TTS engine with OpenAI-compatible HTTP server and Vulkan acceleration (Git version)"
arch=('x86_64' 'aarch64')
url="https://github.com/CrispStrobe/CrispASR"
license=('MIT')
depends=(
  'glibc'
  'libgcc'
  'libgomp'
  'libstdc++'
  'cblas'
  'lame'
  'opencore-amr'
  'opus'
  'opusfile'
  'vulkan-icd-loader'
)
makedepends=(
  'cmake'
  'curl'
  'git'
  'glslang'
  'pkgconf'
  'shaderc'
  'vulkan-headers'
)
optdepends=(
  'curl: automatic model download via -m auto'
  'espeak-ng: phonemizer for Kokoro/Piper TTS backends (loaded via dlopen)'
  'libfdk-aac: decode M4A/AAC audio files (loaded via dlopen)'
)
provides=('crispasr')
conflicts=('crispasr')
backup=('etc/conf.d/crispasr')
options=('!lto')
source=(
  "git+https://github.com/CrispStrobe/CrispASR.git"
  "crispstrobe-ggml::git+https://github.com/CrispStrobe/ggml.git"
  "git+https://github.com/CrispStrobe/c2pa-audio.git"
  "crispasr.service"
  "crispasr.conf"
  "crispasr.sysusers"
  "crispasr.tmpfiles"
)
sha256sums=(
  'SKIP'
  'SKIP'
  'SKIP'
  '46b488a60e519769d5c85b33a29f4a3ee4d973c8bc2bf1c74df3d94ff0b584d2'
  '7e91b90af4fa1cca0d0b5648509dd37173fa1f93ac4519b820306eb565d9157e'
  '683376c5bcb63f1c7ba7c9b2ea5f701ddb312ed3f4a252b414e5c0a9e74da9ad'
  'b0ce7ce71a9e50cc33192d3bfd3644b8ada903df9cc35ca2b3c246f3f8acf06c'
)

pkgver() {
  cd "${srcdir}/${_pkgname}"
  git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
  cd "${srcdir}/${_pkgname}"
  git submodule init
  git config submodule.ggml.url "${srcdir}/crispstrobe-ggml"
  git config submodule.third_party/c2pa-audio.url "${srcdir}/c2pa-audio"
  git -c protocol.file.allow=always submodule update
}

build() {
  cmake -B "${srcdir}/build" -S "${srcdir}/${_pkgname}" \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DCMAKE_INSTALL_LIBDIR=lib \
    -DBUILD_SHARED_LIBS=OFF \
    -DCRISPASR_PORTABLE_CPU=ON \
    -DGGML_NATIVE=OFF \
    -DGGML_CCACHE=OFF \
    -DGGML_VULKAN=ON \
    -DCRISPASR_CURL=ON \
    -DCRISPASR_OPUS=ON \
    -DCRISPASR_BUILD_EXAMPLES=ON \
    -DCRISPASR_BUILD_SERVER=OFF \
    -DCRISPASR_BUILD_TESTS=OFF \
    -DCRISPASR_CPU_OPENBLAS=CRISPASR_CPU_OPENBLAS-NOTFOUND \
    -DCOHERE_OPENBLAS=COHERE_OPENBLAS-NOTFOUND \
    -DOPENBLAS_LIB=OPENBLAS_LIB-NOTFOUND \
    -DCRISPASR_CORE_OPENBLAS=CRISPASR_CORE_OPENBLAS-NOTFOUND \
    -DPARAKEET_OPENBLAS=PARAKEET_OPENBLAS-NOTFOUND \
    -DMBR_OPENBLAS=MBR_OPENBLAS-NOTFOUND \
    -DSENTENCEPIECE_LIB=SENTENCEPIECE_LIB-NOTFOUND \
    -Wno-dev
  cmake --build "${srcdir}/build" --target crispasr-cli
}

check() {
  "${srcdir}/build/bin/crispasr" --help >/dev/null
  "${srcdir}/build/bin/crispasr" --list-backends >/dev/null
}

package() {
  install -Dm755 "${srcdir}/build/bin/crispasr" "${pkgdir}/usr/bin/crispasr"
  install -Dm644 "${srcdir}/crispasr.service" \
    "${pkgdir}/usr/lib/systemd/system/crispasr.service"
  install -Dm644 "${srcdir}/crispasr.conf" "${pkgdir}/etc/conf.d/crispasr"
  install -Dm644 "${srcdir}/crispasr.sysusers" \
    "${pkgdir}/usr/lib/sysusers.d/crispasr.conf"
  install -Dm644 "${srcdir}/crispasr.tmpfiles" \
    "${pkgdir}/usr/lib/tmpfiles.d/crispasr.conf"
  install -Dm644 "${srcdir}/${_pkgname}/LICENSE" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "${srcdir}/${_pkgname}/THIRD_PARTY_NOTICES.txt" \
    "${pkgdir}/usr/share/licenses/${pkgname}/THIRD_PARTY_NOTICES.txt"
}
