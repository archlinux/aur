# Maintainer: monsoon <29970829+monsoon235@users.noreply.github.com>
pkgname=llama.cpp-cuda-bin
pkgver=b13146
pkgrel=1
pkgdesc='llama.cpp upstream prebuilt binaries with the CUDA backend'
arch=('x86_64')
url='https://github.com/ggml-org/llama.cpp'
license=('MIT')
# Upstream binaries link OpenSSL 3 (libssl.so.3), while Arch's openssl is 4.x.
# cuda provides libcudart/libcublas/libcublasLt 13; nvidia-utils provides the driver library libcuda.so.1.
depends=('glibc' 'gcc-libs' 'openssl-3' 'cuda' 'nvidia-utils')
# Conflicts with Arch's llama-cpp (both install /usr/bin/llama-*), but does not provide it:
# its dependents (e.g. digikam) link libllama.so.1 from /usr/lib, while this package keeps
# its libraries private under /usr/lib/llama.cpp-*.
provides=('llama.cpp')
conflicts=('llama.cpp' 'llama-cpp')
options=('!strip' '!debug')
_cudaver=13.5
source=("https://github.com/ggml-org/llama.cpp/releases/download/${pkgver}/llama-${pkgver}-bin-ubuntu-cuda-${_cudaver}-x64.tar.gz")
sha256sums=('56958b6dacec8448e20d7baab3bdae3cd6f4fa3be3d26926455a2ac4ca634d25')

package() {
    local upstream="$srcdir/llama-$pkgver" executable
    test -f "$upstream/LICENSE"
    test -x "$upstream/llama-cli"
    test -x "$upstream/llama-server"
    compgen -G "$upstream/libggml-cuda.so*" >/dev/null

    # Keep executables, plugins, symlinks and accompanying resources together:
    # the upstream binaries and dynamically loaded backends use $ORIGIN.
    install -d "$pkgdir/usr/lib/llama.cpp-cuda" "$pkgdir/usr/bin"
    cp -a "$upstream/." "$pkgdir/usr/lib/llama.cpp-cuda/"
    install -Dm644 "$upstream/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    rm "$pkgdir/usr/lib/llama.cpp-cuda/LICENSE"
    for executable in "$upstream"/llama-*; do
        [[ -f "$executable" && -x "$executable" && "$executable" != *.so* ]] || continue
        ln -s "../lib/llama.cpp-cuda/${executable##*/}" "$pkgdir/usr/bin/${executable##*/}"
    done
}
