# Maintainer: lucas007 <lucaszhou007@163.com>

# AMD's official ROCm Python wheel layer for gfx90a (MI210), installed from
# the whl-next wheel index, i.e. `rocm[libraries,device-gfx90a]==10.2.0`:
#   rocm            meta package (rocm-sdk-core + extras below)
#   rocm-sdk-core   host runtime + amd-smi CLI (+ the amdsmi Python bindings)
#   rocm-sdk-libraries            pre-built math/ML host libraries
#   rocm-sdk-device-gfx90a        pre-compiled gfx90a (MI210) GPU kernels
# This is the python-side ROCm layer, and since 2026-12-09 the ONLY ROCm
# layer for the python-pytorch-rocm-gfx90a / python-vllm-rocm-aiter-gfx90a-git
# chain: everything `import amdsmi` (vLLM platform detection, torch ROCm
# paths) needs lives here, and torch's import-time preloader resolves against
# the bundled SDK libraries via the real rocm_sdk module shipped by the rocm
# meta wheel — neither of those packages needs rocm-gfx90a-bin (/opt/rocm)
# any more. There is deliberately no standalone 'amdsmi' package — the module
# is extracted from AMD's own rocm-sdk-core wheel (share/amd_smi/amdsmi, the
# same code AMD publishes on PyPI).
pkgname=python-rocm-gfx90a
_rocmver=10.2.0
pkgver=10.2.0
pkgrel=4
pkgdesc='AMD ROCm Python wheel layer for gfx90a: rocm[libraries,device-gfx90a] incl. amdsmi bindings'
arch=('x86_64')
url='https://repo.amd.com/rocm/'
license=('MIT')
depends=('python')
# Virtual meta package: this package is the gfx90a (MI210) implementation of
# the ROCm python layer. Consumers that do not care about the concrete GPU
# architecture depend on python-rocm-arch-bundle and let the user pick an
# implementation (currently this one).
provides=("python-rocm-arch-bundle=$_rocmver")
# Mutual exclusions:
# - a generic python-rocm packaging (AMD's PyPI 'rocm' wheel distribution
#   ships the same site-packages trees: rocm_sdk/, _rocm_sdk_*, amdsmi/).
#   Declared even though no python-rocm package exists yet — inert until
#   one appears.
# - the official extra/amdsmi: it installs the same site-packages/amdsmi
#   tree that our wheel layer extracts. Versioned on purpose: rocm-gfx90a-bin's
#   unversioned 'provides amdsmi' does not match a versioned conflict, so
#   the /opt/rocm native stack keeps coexisting.
conflicts=('python-rocm' 'python-rocm-arch-bundle' 'amdsmi>=10')
makedepends=('python-build' 'python-installer' 'python-wheel' 'python-setuptools')
options=('!strip')
source=(
  "rocm-${_rocmver}.tar.gz::https://stable.repo.amd.com/rocm/whl-next/rocm/rocm-${_rocmver}.tar.gz"
  "rocm_sdk_core-${_rocmver}-py3-none-linux_x86_64.whl::https://stable.repo.amd.com/rocm/whl-next/rocm-sdk-core/rocm_sdk_core-${_rocmver}-py3-none-linux_x86_64.whl"
  "rocm_sdk_libraries-${_rocmver}-py3-none-linux_x86_64.whl::https://stable.repo.amd.com/rocm/whl-next/rocm-sdk-libraries/rocm_sdk_libraries-${_rocmver}-py3-none-linux_x86_64.whl"
  "rocm_sdk_device_gfx90a-${_rocmver}-py3-none-linux_x86_64.whl::https://stable.repo.amd.com/rocm/whl-next/rocm-sdk-device-gfx90a/rocm_sdk_device_gfx90a-${_rocmver}-py3-none-linux_x86_64.whl"
)
sha512sums=('9b8eb7a62c6b44898b790a19571005a3f9ac757073fcbcfcf2174e595b5e6ae200498d35176c9f688ac182371e881d3e18805ecb0321ec5be367171fcc526c0b'
            'f0460e5eb6dd5e68f0be89b3284f54f9f7bc3e037969a96bde06ee8e7f80323fcfae343ad3719f9c865965240a2cf4f0d6a5b75533dc7bf8ad01a1f6889ee438'
            '9302c8281223e75a9fb39adf40a39755146fcf8016195eeca1f4f9b7b894a62db45ddeb2ccc976c65454c90504faf70a9efd317739ec8c8e11f345730a70d9c9'
            '6ea8a3d3e95a8687665004401abd20ff1e8935144603a766a74637f6aa77e3f9da1d463f925347871b823b258bd4437f775788c4a9fe1efd023fff036e03e274')

build() {
  cd "rocm-${_rocmver}"
  python -m build --wheel --no-isolation
  cp dist/*.whl "$srcdir/"
}

package() {
  # The SDK wheels share the _rocm_sdk_libraries tree (the device wheel
  # extends it), and python-installer refuses to overwrite existing files,
  # so install each wheel into a staging dir and merge into $pkgdir.
  local _stage
  _stage="$srcdir/_stage"
  local _whl
  for _whl in \
    "$srcdir/rocm-${_rocmver}-py3-none-any.whl" \
    "$srcdir/rocm_sdk_core-${_rocmver}-py3-none-linux_x86_64.whl" \
    "$srcdir/rocm_sdk_libraries-${_rocmver}-py3-none-linux_x86_64.whl" \
    "$srcdir/rocm_sdk_device_gfx90a-${_rocmver}-py3-none-linux_x86_64.whl"
  do
    rm -rf "$_stage"
    python -m installer --destdir="$_stage" "$_whl"
    cp -a "$_stage/." "$pkgdir/"
  done
  rm -rf "$_stage"

  # Drop the wheels' bin/ entry points: they duplicate CLIs that
  # rocm-gfx90a-bin already ships in /opt/rocm/bin, and names like
  # offload-arch clash with system packages (clang). Must run AFTER all
  # wheels are merged, otherwise later wheels re-create usr/bin.
  rm -rf "${pkgdir:?}/usr/bin"

  # Expose the amdsmi Python bindings (bundled in the SDK wheel under
  # share/amd_smi/) as an importable top-level module, matching the layout
  # of AMD's published 'amdsmi' PyPI wheel.
  local _pydir
  _pydir=$(python3 -c "import sysconfig; print(sysconfig.get_path('purelib').lstrip('/'))")
  cp -r "$pkgdir/$_pydir/_rocm_sdk_core/share/amd_smi/amdsmi" "$pkgdir/$_pydir/amdsmi"
}
