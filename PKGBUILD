# Maintainer: TheBill2001 <billtran1632001 at gmail dot com>
# Contributer: Alpin <alpin 'at' alpindale 'dot' dev>
# Author: LostRuins (concedo)

pkgname=koboldcpp-cuda-portable
pkgver=1.126.2
pkgrel=1
pkgdesc="An easy-to-use AI text-generation software for GGML and GGUF models (with CUDA, portable build for old CPUs)"
arch=('x86_64')
url="https://github.com/LostRuins/koboldcpp"
license=('AGPL-3.0-only')
depends=(
    "python"
    "vulkan-icd-loader"
    "cuda"
    "python-requests"
)
optdepends=(
    'python-customtkinter: for GUI launcher'
    'python-darkdetect: for GUI launcher'
    'python-psutil: increasing the process CPU priority'
    'zenity: native file picker dialogs'
    'yad: native file picker dialogs'
    'python-jinja: jinja2 templates'
)
provides=(
    "koboldcpp=$pkgver"
    "koboldcpp-cuda=$pkgver"
)
conflicts=(
    "koboldcpp"
    "koboldcpp-cuda"
)
source=(
    "$pkgname-$pkgver.tar.gz::https://github.com/LostRuins/koboldcpp/archive/refs/tags/v$pkgver.tar.gz"
    'koboldcpp'
    'koboldcpp.desktop'
    'koboldcpp.png'
)
sha256sums=(
    '520ac61e6352689932db8b15695b7a4fd513c1b94c364860dbb9621d58c15e43'
    '9915ba0fbc0931fc61dc0bcaf55394948e43d1328b3c08a12b730416dcd28238'
    '2f2f45a745b30392d01472c1f5e68f82e5e7d7353a4615cf94b9f0cd4fd0505b'
    'd244788c74a693a383bea7db6ab2bb2f762e6020de900be977b16e18dcd20f54'
)
options=(!debug)

build() {
    cd "$srcdir/koboldcpp-$pkgver"
    
    # Mirroring /etc/profile.d/cuda.sh for when cuda is newly install and has not been sourced yet.
    export CUDA_PATH='/opt/cuda'
    export PATH="$PATH:/opt/cuda/bin"
    export NVCC_CCBIN='/usr/bin/g++'

    make LLAMA_VULKAN=1 LLAMA_USE_BUNDLED_GLSLC=0 LLAMA_ADD_CONDA_PATHS=0 LLAMA_CUBLAS=1 LLAMA_ARCHES_CU13=1 LLAMA_PORTABLE=1 LLAMA_NOAVX2=1
}

package() {
    cd "$srcdir"

    install -Dm755 koboldcpp "$pkgdir/usr/bin/koboldcpp"

    install -Dm644 koboldcpp.desktop "$pkgdir/usr/share/applications/koboldcpp.desktop"
    install -Dm644 koboldcpp.png "$pkgdir/usr/share/icons/hicolor/512x512/apps/koboldcpp.png"

    cd "$srcdir/koboldcpp-$pkgver"

    for i in {*.so,embd_res/*,kcpp_adapters/*} {kcpp_agent,koboldcpp}.py kcpp_src/json_to_gbnf.py; do
        install -Dm644 "$i" "$pkgdir/usr/share/koboldcpp/$i"
    done

    install -Dm644 LICENSE.md "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.md"

    for i in src/LLAMACPP_LICENSE ggml/src/GGML_LICENSE otherarch/{acestep/ACESTEP_LICENSE,audiocpp/upstream/AUDIOCPP_LICENSE,qwen3tts/QWEN3TTS_LICENSE,sdcpp/SDCPP_LICENSE,ttscpp/TTSCPP_LICENSE}; do
        install -Dm644 "$i" "${pkgdir}/usr/share/licenses/${pkgname}/$(basename "$i")"
    done

    # Compile Python scripts
    for i in "$pkgdir/usr/share/koboldcpp"/*.py; do
        python -m compileall -q -o 0 -o 1 -d '/usr/share/koboldcpp' "$i"
    done

    for i in "$pkgdir/usr/share/koboldcpp/kcpp_src"/*.py; do
        python -m compileall -q -o 0 -o 1 -d '/usr/share/koboldcpp/kcpp_src' "$i"
    done
}

