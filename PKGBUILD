# Maintainer: monsoon235 <29970829+monsoon235@users.noreply.github.com>
pkgname=llama.cpp-openvino-bin
pkgver=b13732
pkgrel=2
pkgdesc='llama.cpp upstream prebuilt binaries with the OpenVINO backend'
arch=('x86_64')
url='https://github.com/ggml-org/llama.cpp'
license=('MIT')
depends=('glibc' 'libgcc' 'libstdc++' 'libgomp' 'openssl-3' 'level-zero-loader' 'intel-compute-runtime' 'ocl-icd' 'hwloc')
optdepends=('intel-npu-driver: Intel NPU inference')
# Conflicts with Arch's llama-cpp (both install /usr/bin/llama-*), but does not provide it:
# its dependents (e.g. digikam) link libllama.so.1 from /usr/lib, while this package keeps
# its libraries private under /usr/lib/llama.cpp-*.
provides=('llama.cpp')
conflicts=('llama.cpp' 'llama-cpp')
options=('!strip' '!debug')
_openvinover=2026.5.1
source=("https://github.com/ggml-org/llama.cpp/releases/download/${pkgver}/llama-${pkgver}-bin-ubuntu-openvino-${_openvinover}-x64.tar.gz")
sha256sums=('2ae18a906b08d840c2956e941b22bf7eab80455cc24440d936faecf2f9f0609e')

package() {
    local upstream="$srcdir/llama-$pkgver" executable
    test -f "$upstream/LICENSE"
    test -x "$upstream/llama-cli"
    test -x "$upstream/llama-server"
    compgen -G "$upstream/libggml-openvino.so*" >/dev/null
    compgen -G "$upstream/libopenvino_intel_npu_plugin.so" >/dev/null

    # Keep the upstream executables and backend libraries together for $ORIGIN lookups.
    install -d "$pkgdir/usr/lib/llama.cpp-openvino" "$pkgdir/usr/bin"
    cp -a "$upstream/." "$pkgdir/usr/lib/llama.cpp-openvino/"
    install -Dm644 "$upstream/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    rm "$pkgdir/usr/lib/llama.cpp-openvino/LICENSE"
    for executable in "$upstream"/llama "$upstream"/llama-* "$upstream"/ggml-rpc-server; do
        [[ -f "$executable" && -x "$executable" && "$executable" != *.so* ]] || continue
        ln -s "../lib/llama.cpp-openvino/${executable##*/}" "$pkgdir/usr/bin/${executable##*/}"
    done
}
