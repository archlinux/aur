# Maintainer: uwuclxdy <37777261+uwuclxdy@users.noreply.github.com>

pkgname=zluda-preview-bin
pkgver=7.preview.28
pkgrel=1
pkgdesc='CUDA on AMD GPUs (pre-release ZLUDA binary).'
arch=('x86_64')
url='https://github.com/vosen/ZLUDA'
license=('Apache-2.0 OR MIT')
depends=('gcc-libs' 'glibc' 'hip-runtime-amd' 'hipblaslt' 'hipfft' 'miopen-hip' 'rocblas' 'rocm-smi-lib' 'rocsparse')
provides=('zluda')
conflicts=('zluda' 'zluda-git' 'nvidia-utils')
options=(!strip !debug)

_tag=v7-preview.28
_commit=ad4e0ac0

source=(
    "zluda-linux-${_commit}.tar.gz::https://github.com/vosen/ZLUDA/releases/download/${_tag}/zluda-linux-${_commit}.tar.gz"
    "LICENSE-MIT::https://raw.githubusercontent.com/vosen/ZLUDA/${_tag}/LICENSE-MIT"
)
sha256sums=('a4be745b52f25e22f9ee75f39f7ccd8c3f1a523a2f869592e378acd3d666ed56'
            '23f18e03dc49df91622fe2a76176497404e46ced8a715d9d2b67a7446571cca3')

package() {
    install -d -m755 "${pkgdir}/usr/lib"
    cp -dr --no-preserve=ownership zluda/lib*.so* zluda/zluda_ld "${pkgdir}/usr/lib/"

    install -dm755 "${pkgdir}/usr/lib/zluda"
    cp -dr --no-preserve=ownership zluda/trace zluda/trace_nvidia "${pkgdir}/usr/lib/zluda/"

    # Upstream writes these links relative to its own zluda/ dir. The real libraries land a
    # level higher than that here, so every target needs one more ../ to resolve.
    for _l in "${pkgdir}"/usr/lib/zluda/{trace,trace_nvidia}/*; do
        if [[ -L $_l ]]; then
            ln -sfn "../$(readlink "$_l")" "$_l"
        fi
    done

    install -Dm755 zluda/zluda_ld         "${pkgdir}/usr/bin/zluda_ld"
    install -Dm755 zluda/ptxas            "${pkgdir}/usr/bin/ptxas"
    install -Dm755 zluda/zluda_precompile "${pkgdir}/usr/bin/zluda_precompile"

    install -Dm644 LICENSE-MIT -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}
