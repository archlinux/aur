# Maintainer: Daniel Bershatsky <bepshatsky@yandex.ru>

pkgname=python-jaxlib-cuda
pkgver=0.12.1
pkgrel=1
pkgdesc='XLA library for JAX'
arch=('x86_64')
url='https://github.com/jax-ml/jax'
license=('Apache-2.0')
groups=('jax')
depends=(
    'cuda>=13.4'
    'cudnn>=9.12.0'
    'nccl>=2.30.7'
    "python-jaxlib=$pkgver"
    'python-ml-dtypes'
    'python-numpy'
    'python-scipy'
)
makedepends=(
    'clang20'
    'python-build'
    'python-installer'
    'python-setuptools'
    'python-wheel'
    'xxd'
)
_bazel_ver=9.3.1
_xla_sha='97b8433b3ed82b78b742f751d2c7f510e5d78d25'
source=("jax-${pkgver}.tar.gz::$url/archive/refs/tags/jax-v${pkgver}.tar.gz"
        "jax-xla-${pkgver}.tar.gz::https://github.com/openxla/xla/archive/${_xla_sha}.tar.gz"
        "https://releases.bazel.build/${_bazel_ver}/release/bazel-${_bazel_ver}-linux-x86_64"
        'bazelrc.sh'
        'jax.diff'
        'xla.diff')
noextract=("bazel-${_bazel_ver}-linux-x86_64")
sha256sums=('be61de89ec651bd896544cab1bfb458286625c1749a73b0d143971eb5291d96a'
            'd938d6b873fa15c8f0c017bb58da4757fe78901ae2677ac88d24ed5a51763bb2'
            '7f775b54bbec487efaf0f49ccda1d2ed02cd34f582edfdd6aeeec76e39ef585c'
            'SKIP'
            'SKIP'
            'SKIP')

prepare() {
    mkdir -p {base,cache,repo,sandbox}

    install -m755 "bazel-${_bazel_ver}-linux-x86_64" bazel

    env -i srcdir="${srcdir}" envsubst < bazelrc.sh > bazelrc

    cd "$srcdir/jax-jax-v$pkgver"
    patch -Np1 -i "$srcdir/jax.diff"

    cd "$srcdir/xla-$_xla_sha"
    # The local module override bypasses the patches in JAX's archive_override.
    patch -Np1 -i "$srcdir/jax-jax-v$pkgver/third_party/xla/wsl_vmm_large_allocations.patch"
    patch -Np1 -i "$srcdir/xla.diff"
}

build() {
    cd jax-jax-v$pkgver

    # ArchLinux have been started to use source fortification level 3 since
    # 2023. It is too restrictive to build complex projects.
    #
    # [rfc0017]: https://rfc.archlinux.page/0017-increase-fortification-level/
    export CFLAGS="${CFLAGS/-Wp,-D_FORTIFY_SOURCE=3/} -U_FORTIFY_SOURCE -D_FORTIFY_SOURCE=2"
    export CXXFLAGS="${CXXFLAGS/-Wp,-D_FORTIFY_SOURCE=3/} -U_FORTIFY_SOURCE -D_FORTIFY_SOURCE=2"

    ../bazel --bazelrc=../bazelrc build \
        --override_module=xla="${srcdir}/xla-${_xla_sha}" \
        //jaxlib/tools:jax_cuda13_plugin_wheel \
        //jaxlib/tools:jax_cuda13_pjrt_wheel
}

package() {
    cd jax-jax-v$pkgver
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"

    python -m installer --compile-bytecode=1 --destdir="$pkgdir" \
        "bazel-bin/jaxlib/tools/dist/jax_cuda13_plugin-${pkgver}-cp314-cp314-manylinux_2_27_x86_64.whl" \
        "bazel-bin/jaxlib/tools/dist/jax_cuda13_pjrt-${pkgver}-py3-none-manylinux_2_27_x86_64.whl"
}
