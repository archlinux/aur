# Maintainer: lucas007 <lucaszhou007@163.com>

# AMD's official prebuilt torch 2.15.0+rocm10.2.0 stack for gfx1201:
# the exact wheels from AMD's whl-next index plus their gfx1201 device packs.
# The python-side ROCm layer (AMD's SDK wheel distribution) comes from
# python-rocm-gfx1201, which ships the real rocm_sdk manager, AMD's bundled
# ROCm libraries and the amdsmi bindings — this package therefore needs
# neither rocm-gfx1201-bin nor /opt/rocm.
pkgname=python-pytorch-rocm-gfx1201
_pyabi=cp314
_torchver=2.15.0+rocm10.2.0
_tvver=0.29.2+rocm10.2.0
_taver=2.11.1+rocm10.2.0
_tritonver=3.9.0+git0a6e13e6.rocm10.2.0
pkgver=2.15.0
pkgrel=2
pkgdesc='AMD prebuilt PyTorch 2.15.0 + ROCm 10.2 with gfx1201 kernels'
arch=('x86_64')
url='https://repo.amd.com/rocm/'
license=('BSD-3-Clause' 'MIT')
depends=(
  # Wheels are ABI-specific (currently cp314, see _pyabi); do not allow
  # installing under a Python whose C ABI cannot load the bundled extension.
  'python>=3.14'
  # AMD's SDK wheel layer (rocm[libraries,device-gfx1201]): provides the
  # importable rocm_sdk manager that torch's import-time preloader resolves
  # against AMD's bundled ROCm libraries, plus the amdsmi bindings used by
  # torch's ROCm paths (and vLLM's platform detection). Self-sufficient: no
  # system ROCm (/opt/rocm) required, unlike the generic official
  # rocm-hip-sdk, which is NOT a substitute.
  'python-rocm-gfx1201'
  'python-filelock'
  'python-typing_extensions'
  'python-setuptools'
  'python-sympy>=1.13.3'
  'python-networkx>=2.5.1'
  'python-jinja'
  'python-fsspec>=0.8.5'
  'python-numpy'
  'python-pillow'
)
optdepends=(
  'python-tqdm: progress bars in torch.hub / ONNX export'
  'python-tabulate: distributed / fx table printing'
  'python-rich: distributed tensor debug visualisation'
  'python-safetensors: safetensors checkpoint support'
  'python-aiohttp: distributed RPC / elastic'
  'python-redis: distributed elastic rendezvous'
  'python-hypothesis: property-based tests'
  'python-pytest: torch.testing'
  'python-yaml: torch._library fake-profile (profiling) mode'
  'python-psutil: triton testing utilities / torch test internals'
)
provides=(
  "python-pytorch=$_torchver"
  "python-torchvision=$_tvver"
  "python-torchaudio=$_taver"
  "python-triton=$_tritonver"
  # Virtual meta package: this package is the gfx1201 implementation
  # of the torch-on-ROCm stack. Arch-neutral consumers (funasr-rocm-git,
  # mineru-rocm, ...) depend on the virtual name and let the user
  # pick an implementation at install time.
  "python-pytorch-rocm-arch-bundle=$pkgver"
)
conflicts=('python-pytorch-rocm-arch-bundle' 'python-pytorch' 'python-torchvision' 'python-torchaudio' 'python-triton'
           'python-pytorch-rocm' 'python-pytorch-opt-rocm' 'python-pytorch-rocm-gfx1201-bin'
           'python-pytorch-cuda' 'python-pytorch-opt' 'python-pytorch-opt-cuda'
           'python-pytorch-xpu' 'python-pytorch-opt-xpu' 'python-torchvision-cuda')
makedepends=('python-installer' 'python-wheel')
options=('!strip')
source=(
  "torch-${_torchver}-${_pyabi}-${_pyabi}-linux_x86_64.whl::https://stable.repo.amd.com/rocm/whl-next/torch/torch-${_torchver/+/%2B}-${_pyabi}-${_pyabi}-linux_x86_64.whl"
  "amd_torch_device_gfx1201-${_torchver}-${_pyabi}-${_pyabi}-linux_x86_64.whl::https://stable.repo.amd.com/rocm/whl-next/amd-torch-device-gfx1201/amd_torch_device_gfx1201-${_torchver/+/%2B}-${_pyabi}-${_pyabi}-linux_x86_64.whl"
  "torchvision-${_tvver}-py3-none-linux_x86_64.whl::https://stable.repo.amd.com/rocm/whl-next/torchvision/torchvision-${_tvver/+/%2B}-py3-none-linux_x86_64.whl"
  "amd_torchvision_device_gfx1201-${_tvver}-py3-none-linux_x86_64.whl::https://stable.repo.amd.com/rocm/whl-next/amd-torchvision-device-gfx1201/amd_torchvision_device_gfx1201-${_tvver/+/%2B}-py3-none-linux_x86_64.whl"
  "torchaudio-${_taver}-py3-none-linux_x86_64.whl::https://stable.repo.amd.com/rocm/whl-next/torchaudio/torchaudio-${_taver/+/%2B}-py3-none-linux_x86_64.whl"
  "triton-${_tritonver}-${_pyabi}-${_pyabi}-linux_x86_64.whl::https://stable.repo.amd.com/rocm/whl-next/triton/triton-${_tritonver/+/%2B}-${_pyabi}-${_pyabi}-linux_x86_64.whl"
)
# Source aliases keep canonical wheel filenames so python -m installer can
# parse compatibility tags from them.
sha512sums=('1c7feb72b62bf243617359b3ed9e7f318d87d542bcc25b8dae93ad090a3bc5e02df229ad4bd19a65d2cb2712c014b01530c4aca0430abf977db418f1f8bd0447'
            '3aee0977635056553ff6df3a4845bc813c2a60612a0e7f91c6bf34d238ed290aeda4b0460d69fc0121167901765c79ad989d201c51bdd765c51cff59e719b18c'
            '8ad626f6a8a551e7ae23af047e2d224e03af1797d2feb32c1592b80482b5f1fbd61ea9ba2d04fbab4d2ff97015637861fe2789b4cc5ae3e67253a86eae313571'
            '15801acc0b4f0bee4fa2e496b49aa143b1e6b14f1ce97f1f828a550a82d8971b77a99325bd501cb6d4ec6089f1061f09f084881d3c200a2bdbc7becc24bcb2b3'
            '70a9932acc402c810bcf34c6209051da0169ed64e387591bbd97a7903cf5c6ad37c9dcc2d387c4a084f8fbd7be32283d4c7b21209d702f428690d9ad0002d859'
            '02851132b233b41a7c2e06d795b79ae845029fd5ae7f3f48d3a68c332ee4faf70892ce3aebe3d91936bd3dc7227fe57c029655076bcc88239dbc1ec7a1e1a43a')


package() {
  local _pydir
  _pydir=$(python3 -c "import sysconfig; print(sysconfig.get_path('purelib').lstrip('/'))")
  local site="$pkgdir/$_pydir"
  install -d "$site"

  python -m installer --destdir="$pkgdir" \
    "$srcdir"/torch-${_torchver}-${_pyabi}-${_pyabi}-linux_x86_64.whl \
    "$srcdir"/amd_torch_device_gfx1201-${_torchver}-${_pyabi}-${_pyabi}-linux_x86_64.whl \
    "$srcdir"/torchvision-${_tvver}-py3-none-linux_x86_64.whl \
    "$srcdir"/amd_torchvision_device_gfx1201-${_tvver}-py3-none-linux_x86_64.whl \
    "$srcdir"/torchaudio-${_taver}-py3-none-linux_x86_64.whl \
    "$srcdir"/triton-${_tritonver}-${_pyabi}-${_pyabi}-linux_x86_64.whl

  # NOTE: no rocm_sdk.py shim here — python-rocm-gfx1201 (hard dep) provides
  # the real rocm_sdk module that loads AMD's bundled libraries, which takes
  # precedence over any same-named module file anyway.

  # NOTE: do NOT run patchelf on the AMD wheels. Their RUNPATH already carries
  # the correct $ORIGIN-relative entries (torch/lib/*.so use $ORIGIN, _C.so uses
  # $ORIGIN/lib). The extra /opt/... entries point to nonexistent AMD build-host
  # paths and are harmlessly ignored by ld.so. Stripping them with patchelf
  # breaks torch with "libtorch_python.so: cannot open shared object file".

  # Upstream license texts.
  install -Dm644 /dev/stdin "$pkgdir/usr/share/licenses/$pkgname/LICENSE" < <(
    bsdtar -xOf "$srcdir"/torch-${_torchver}-${_pyabi}-${_pyabi}-linux_x86_64.whl \
      torch-${_torchver}.dist-info/licenses/LICENSE
  )
  install -Dm644 /dev/stdin "$pkgdir/usr/share/licenses/$pkgname/TRITON-LICENSE" < <(
    bsdtar -xOf "$srcdir"/triton-${_tritonver}-${_pyabi}-${_pyabi}-linux_x86_64.whl \
      triton-${_tritonver}.dist-info/licenses/LICENSE
  )
}
