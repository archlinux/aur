# Maintainer: monsoon235 <29970829+monsoon235@users.noreply.github.com>
pkgname=llama.cpp-cuda-stable-bin
pkgver=1.2.0
pkgrel=2
pkgdesc='llama.cpp official stable release prebuilt binaries with the CUDA backend'
arch=('x86_64')
url='https://github.com/ggml-org/llama.cpp'
license=('MIT')
# Upstream binaries link OpenSSL 3 (libssl.so.3), while Arch's openssl is 4.x.
# cuda provides libcudart/libcublas/libcublasLt 13; nvidia-utils provides the driver library libcuda.so.1.
depends=('glibc' 'libgcc' 'libstdc++' 'libgomp' 'openssl-3' 'cuda' 'nvidia-utils')
# Conflicts with Arch's llama-cpp (both install /usr/bin/llama-*), but does not provide it:
# its dependents (e.g. digikam) link libllama.so.1 from /usr/lib, while this package keeps
# its libraries private under /usr/lib/llama.cpp-*.
provides=('llama.cpp')
conflicts=('llama.cpp' 'llama-cpp')
options=('!strip' '!debug')
# Upstream stable releases (vX.Y.Z) carry no binaries; their nightly-tag.txt asset
# names the build whose binaries make up the release.
_build=b13368
_cudaver=13.5
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/ggml-org/llama.cpp/releases/download/${_build}/llama-${_build}-bin-ubuntu-cuda-${_cudaver}-x64.tar.gz")
sha256sums=('5e02a5c20816617e12a1a80bccb28adb796effd60a277280bedece458d7f3ebd')

package() {
    local upstream="$srcdir/llama-$_build" executable
    test -f "$upstream/LICENSE"
    test -x "$upstream/llama-cli"
    test -x "$upstream/llama-server"
    compgen -G "$upstream/libggml-cuda.so*" >/dev/null

    # Keep executables, plugins, symlinks and accompanying resources together:
    # the upstream binaries and dynamically loaded backends use $ORIGIN.
    install -d "$pkgdir/usr/lib/llama.cpp-cuda-stable" "$pkgdir/usr/bin"
    cp -a "$upstream/." "$pkgdir/usr/lib/llama.cpp-cuda-stable/"
    install -Dm644 "$upstream/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    rm "$pkgdir/usr/lib/llama.cpp-cuda-stable/LICENSE"
    for executable in "$upstream"/llama "$upstream"/llama-* "$upstream"/ggml-rpc-server; do
        [[ -f "$executable" && -x "$executable" && "$executable" != *.so* ]] || continue
        ln -s "../lib/llama.cpp-cuda-stable/${executable##*/}" "$pkgdir/usr/bin/${executable##*/}"
    done
}
