# Maintainer: devcxl <64475363+devcxl@users.noreply.github.com>

pkgname=fcitx5-voice-input
pkgver=0.7.0
pkgrel=1
# 上游不再随 release 提供源码压缩包，改用 tag 归档；归档不含 git 子模块，
# 故单独拉取 Silero VAD 模型与 sherpa-onnx 源码，并在 prepare() 中回填。
_silero_vad_commit=dbacf536adadf42210f37ae50fbaf75f6235b3cf
_sherpa_onnx_commit=34eba5a27220026b5981b633981c53205515067d
# sherpa-onnx 在 configure 阶段通过 FetchContent 下载以下依赖（版本与哈希
# 取自 sherpa-onnx 34eba5a 内的 cmake/*.cmake，以及其递归依赖 kaldi-decoder、
# kaldifst 的 cmake 模块）。
# 预先把同名归档放在源码根目录，即可让上游的“离线构建”分支命中本地文件。
_sherpa_onnx_deps=(
    'eigen-5.0.1.tar.gz'
    'json-3.12.0.tar.gz'
    'kaldi-decoder-0.3.0.tar.gz'
    'kaldi-native-fbank-1.22.3.tar.gz'
    'kaldifst-1.8.0.tar.gz'
    'kissfft-febd4caeed32e33ad8b2e0bb5ea77542c40f18ec.zip'
    'openfst-1.8.5-2026-07-09.tar.gz'
    'simple-sentencepiece-0.7.tar.gz'
)
pkgdesc="Fcitx5 voice input addon with cloud ASR and local sherpa-onnx ASR"
arch=('x86_64')
url="https://github.com/devcxl/fcitx5-voice-input"
license=('LGPL-3.0-or-later')
options=('!debug')
depends=(
    'fcitx5'
    'jsoncpp'
    'curl'
    # 虚拟包：onnxruntime-cpu / onnxruntime-cuda 等任一实现均可满足。
    'onnxruntime'
    'zlib'
    'libpulse'
    'openssl'
    'libarchive'
)
# PipeWire 为 PulseAudio 基线失败时的可选直连回退；
# fcitx5-qt 提供 fcitx5-configtool 中本地模型管理界面的插件宿主。
optdepends=(
    'pipewire: PipeWire direct capture fallback backend'
    'fcitx5-qt: local model management UI in fcitx5-configtool'
)
makedepends=(
    'cmake'
    'pkg-config'
    'gettext'
    'pipewire'
    'qt6-base'
    'fcitx5-qt'
)
source=(
    "${pkgname}-${pkgver}.tar.gz::https://github.com/devcxl/${pkgname}/archive/refs/tags/v${pkgver}.tar.gz"
    "silero_vad.onnx::https://raw.githubusercontent.com/snakers4/silero-vad/${_silero_vad_commit}/src/silero_vad/data/silero_vad.onnx"
    "sherpa-onnx-${_sherpa_onnx_commit}.tar.gz::https://github.com/k2-fsa/sherpa-onnx/archive/${_sherpa_onnx_commit}.tar.gz"
    'eigen-5.0.1.tar.gz::https://gitlab.com/libeigen/eigen/-/archive/5.0.1/eigen-5.0.1.tar.gz'
    'json-3.12.0.tar.gz::https://github.com/nlohmann/json/archive/refs/tags/v3.12.0.tar.gz'
    'kaldi-decoder-0.3.0.tar.gz::https://github.com/k2-fsa/kaldi-decoder/archive/refs/tags/v0.3.0.tar.gz'
    'kaldi-native-fbank-1.22.3.tar.gz::https://github.com/csukuangfj/kaldi-native-fbank/archive/refs/tags/v1.22.3.tar.gz'
    'kaldifst-1.8.0.tar.gz::https://github.com/k2-fsa/kaldifst/archive/refs/tags/v1.8.0.tar.gz'
    'kissfft-febd4caeed32e33ad8b2e0bb5ea77542c40f18ec.zip::https://github.com/mborgerding/kissfft/archive/febd4caeed32e33ad8b2e0bb5ea77542c40f18ec.zip'
    'openfst-1.8.5-2026-07-09.tar.gz::https://github.com/csukuangfj/openfst/archive/refs/tags/v1.8.5-2026-07-09.tar.gz'
    'simple-sentencepiece-0.7.tar.gz::https://github.com/pkufool/simple-sentencepiece/archive/refs/tags/v0.7.tar.gz'
)
sha256sums=(
    'c6f5b6d89b17c48d27aff16130049b8d9bc2f992f5464977a57080e63e78198f'
    '1a153a22f4509e292a94e67d6f9b85e8deb25b4988682b7e174c65279d8788e3'
    '094bf07c11717793561b9417ca2271c59d1cc77f133b5ef2801dab5562e5530e'
    'e9c326dc8c05cd1e044c71f30f1b2e34a6161a3b6ecf445d56b53ff1669e3dec'
    '4b92eb0c06d10683f7447ce9406cb97cd4b453be18d7279320f7b2f025c10187'
    'b9f34cfb4fd3b1344100eead79ef4d37aa15962274b9e3056de345021f76a1b0'
    '9176cc66fc7ce1edf85cf355b06e320c57db6297df74277f575183468893cf61'
    '3f247b7e5a2409071202f5e2bc6200060f66728c0a3443c03923ad2723e040b3'
    '497103e664168ebe39580b757adbe616f6cf85a16572af581ca7bc42d0ab13fd'
    '2ff712a32952fcb01d351121a6bc8ccf4fdc6b2aa06ce8df2b3095dedd518c0e'
    '1748a822060a35baa9f6609f84efc8eb54dc0e74b9ece3d82367b7119fdc75af'
)

prepare() {
    local srcroot="${srcdir}/${pkgname}-${pkgver}"
    local dep

    # Silero VAD 模型来自子模块，归档中只有空目录。
    install -Dm644 "${srcdir}/silero_vad.onnx" \
        "${srcroot}/third_party/silero-vad/src/silero_vad/data/silero_vad.onnx"

    # sherpa-onnx 源码来自子模块，归档中只有空目录。
    rm -rf "${srcroot}/third_party/sherpa-onnx"
    mv "${srcdir}/sherpa-onnx-${_sherpa_onnx_commit}" \
        "${srcroot}/third_party/sherpa-onnx"

    # 满足 sherpa-onnx 的 FetchContent 本地归档探测，避免 configure 阶段联网。
    for dep in "${_sherpa_onnx_deps[@]}"; do
        cp "${srcdir}/${dep}" "${srcroot}/"
    done
}

build() {
    cd "${srcdir}/${pkgname}-${pkgver}"
    # sherpa-onnx 的日志宏把源文件路径写进字符串；重映射 $srcdir，避免打包产物
    # 泄漏构建目录（makepkg 会对 “包内含有对 $srcdir 的引用” 发出警告）。
    cmake -B build \
        -DCMAKE_BUILD_TYPE=Release \
        -DCMAKE_INSTALL_PREFIX=/usr \
        -DCMAKE_C_FLAGS="${CFLAGS:-} -ffile-prefix-map=${srcdir}=." \
        -DCMAKE_CXX_FLAGS="${CXXFLAGS:-} -ffile-prefix-map=${srcdir}=." \
        -DBUILD_TESTS=OFF \
        -DENABLE_SHERPA_ONNX=ON \
        -DENABLE_MODEL_MANAGER_GUI=ON
    cmake --build build --parallel "$(nproc)"
}

package() {
    cd "${srcdir}/${pkgname}-${pkgver}"
    cmake --install build --prefix "${pkgdir}/usr"
}
