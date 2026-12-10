# Maintainer: monsoon <29970829+monsoon235@users.noreply.github.com>
pkgname=llama.cpp-rocm-bin
pkgver=b13146
pkgrel=1
pkgdesc='llama.cpp upstream prebuilt binaries with the ROCm backend'
arch=('x86_64')
url='https://github.com/ggml-org/llama.cpp'
license=('MIT')
# Initial dependency candidates. Confirm with scripts/docker-check.sh before publishing.
depends=('glibc' 'gcc-libs' 'openssl-3' 'hip-runtime-amd' 'hipblas' 'rocblas')
# Conflicts with Arch's llama-cpp (both install /usr/bin/llama-*), but does not provide it:
# its dependents (e.g. digikam) link libllama.so.1 from /usr/lib, while this package keeps
# its libraries private under /usr/lib/llama.cpp-*.
provides=('llama.cpp')
conflicts=('llama.cpp' 'llama-cpp')
options=('!strip' '!debug')
_rocmver=10.0
source=("https://github.com/ggml-org/llama.cpp/releases/download/${pkgver}/llama-${pkgver}-bin-ubuntu-rocm-${_rocmver}-x64.tar.gz")
sha256sums=('32d7a1951d0d0022a5a1c0dd952299fe8899180102f5a950d780c569ee12c463')

package() {
    local upstream="$srcdir/llama-$pkgver" executable
    test -f "$upstream/LICENSE"
    test -x "$upstream/llama-cli"
    test -x "$upstream/llama-server"
    compgen -G "$upstream/libggml-hip.so*" >/dev/null

    # Keep executables, plugins, symlinks and accompanying resources together:
    # the upstream binaries and dynamically loaded backends use $ORIGIN.
    install -d "$pkgdir/usr/lib/llama.cpp-rocm" "$pkgdir/usr/bin"
    cp -a "$upstream/." "$pkgdir/usr/lib/llama.cpp-rocm/"
    install -Dm644 "$upstream/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    rm "$pkgdir/usr/lib/llama.cpp-rocm/LICENSE"
    for executable in "$upstream"/llama-*; do
        [[ -f "$executable" && -x "$executable" && "$executable" != *.so* ]] || continue
        ln -s "../lib/llama.cpp-rocm/${executable##*/}" "$pkgdir/usr/bin/${executable##*/}"
    done
}
