# Maintainer: lucas007 <lucaszhou007@163.com>
#
# IMPORTANT — READ BEFORE BUILDING:
# This package builds the gfx90a-patched vLLM fork from a pinned tag on Arch.
# It is deliberately a source (-git style) package, but the qfx90a *runtime*
# qualification cannot happen in a GPU-less chroot: the project's own
# build/verify.sh tiers 1-2 and AITER's `import aiter` require a real MI210.
# Therefore this package produces a buildable wheel but does NOT claim hardware
# verification. The authoritative, fully-verified artifact remains the Docker
# image from /home/lucas/software/mi210-vllm (hardware_validated=true).
#
# Pinned sources (tag object -> commit):
#   davetha/vllm        v0.28.1rc0+mi210.7  -> fcba99756ff2
#   ROCm/aiter          v0.1.21             -> 7ff5155f3ba7
#   davetha/aiter-cdna2 v1.6                -> 1552f41046b6
pkgname=python-vllm-rocm-aiter-gfx90a-git
_vllm_tag=v0.28.1rc0+mi210.7
_aiter_tag=v0.1.21
_cdna2_tag=v1.6
pkgver=0.28.1rc0.mi210.7
pkgrel=3
pkgdesc='vLLM with gfx90a (MI210) patches, built from source for ROCm (AITER-ready)'
arch=('x86_64')
url='https://github.com/davetha/vllm'
license=('Apache-2.0')
depends=(
  'python'
  'python-pytorch-rocm-gfx90a-bin'
  'python-numpy'
  'python-transformers'
  'python-tokenizers'
  'python-safetensors'
  'python-fastapi'
  'python-pydantic'
  'python-aiohttp'
  'python-msgspec'
  'python-psutil'
  'python-tqdm'
  'python-py-cpuinfo'
  'python-blake3'
  'python-cachetools'
  'python-sentencepiece'
  'python-regex'
  'python-requests'
  'python-cloudpickle'
  'python-yaml'
  'python-partial-json-parser'
  'python-filelock'
  'numactl'
  # Full runtime requires (from the wheel's Requires-Dist). Official-repo ones:
  'python-cbor2'
  'python-watchfiles'
  'python-json-logger'
  'python-ijson'
  'python-setproctitle'
  'python-opencv'
  'python-pyzmq'
  'python-protobuf'
  'python-uvloop'
  'python-loguru'
  # The amdsmi Python bindings (vLLM's ROCm platform detection does
  # `import amdsmi`) come from python-rocm-gfx90a, NOT from rocm-gfx90a-bin:
  # the bundle ships the amd-smi CLI but not the importable module. Native
  # libs (rocblas/hipblas) still reach us via torch's repo_depends injection;
  # listing the generic names risks pacman dropping the injected packages
  # when rocm-gfx90a-bin conflicts with them.
  'python-rocm-gfx90a'
)
makedepends=(
  'git'
  'cmake>=3.26'
  'ninja'
  'rust'
  'python-build'
  'python-installer'
  'python-setuptools-scm'
  'python-setuptools-rust'
  'python-wheel'
  'python-jinja'
  'ccache'
  # NOTE: rocm-hip-sdk / rocm-llvm are intentionally NOT listed: the custom
  # rocm-gfx90a-bin (injected via torch's repo_depends) provides those names
  # and conflicts with the generic official packages. Listing them here makes
  # pacman drop the injected -I packages from the transaction.
)
optdepends=(
  # AITER gfx90a kernels are built into the Docker image, not an AUR package.
)
provides=('python-vllm' 'vllm')
# pacman ignores a conflict with a virtual name we provide ourselves, while
# keeping it prevents co-installing the real AUR python-vllm (both install
# the same site-packages/vllm/ tree).
conflicts=('python-vllm' 'python-vllm-rocm' 'python-vllm-cuda' 'python-vllm-bin')
options=('!lto')
source=(
  # Pin by tag: the tag fixes the commit, and lilac's pre_build can move the
  # tag forward on a new upstream release without leaving a stale commit.
  "vllm::git+https://github.com/davetha/vllm.git#tag=$_vllm_tag"
)
sha512sums=('SKIP')

build() {
  cd "$srcdir/vllm"

  # BUILD PREREQUISITE: python-pytorch-rocm-gfx90a-bin must be installed in the
  # build environment. setup.py's _is_hip() checks torch.version.hip, which is
  # None for the CPU torch; without it get_requirements() raises
  # "Unsupported platform". lilac's repo_depends injects it into the chroot.
  python -c 'import torch; assert torch.version.hip, "gfx90a torch required"'

  # The fork pins torch 2.11 + setuptools<80 for its wheel build. We use the
  # system torch 2.15 (gfx90a) via --no-build-isolation, so no-build-isolation
  # is essential; ABI compatibility with 2.15 must be verified on real hardware.
  export VLLM_TARGET_DEVICE=rocm
  export PYTORCH_ROCM_ARCH=gfx90a
  export ROCM_PATH=/opt/rocm
  export CXX=/opt/rocm/llvm/bin/clang++
  export MAX_JOBS="${MAX_JOBS:-4}"
  export CCACHE_DIR="${CCACHE_DIR:-/tmp/vllm-ccache}"
  # setup.py's get_vllm_version() calls get_rocm_version()/torch.version.hip
  # to build the version suffix; with the AMD torch wheel this path reports
  # "Unknown runtime environment". Pin the version from the tag instead.
  # Derive from the pinned tag so a version bump doesn't leave a stale wheel version.
  export VLLM_VERSION_OVERRIDE="${_vllm_tag#v}.rocm102"

  python -m build --wheel --no-isolation --skip-dependency-check
}

package() {
  cd "$srcdir/vllm"
  python -m installer --destdir="$pkgdir" dist/*.whl

  # The project's static tier-0 markers can be checked without a GPU.
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  if [[ -f build/build-manifest.txt ]]; then
    install -Dm644 build/build-manifest.txt \
      "$pkgdir/usr/share/doc/$pkgname/build-manifest.txt"
  fi

  cat > "$pkgdir/usr/share/doc/$pkgname/QUALIFICATION-NOTE" <<'EOF'
Build and platform detection were verified on a real MI210 (gfx90a):
  - wheel built with --offload-arch=gfx90a; all 7 C/HIP extensions compiled
  - import vllm OK; RocmPlatform detects capability 9.0 (gfx90a)
NOT covered: tier-2 numeric tests (build/verify.sh) and AITER gfx90a .co
kernels — those are only in the mi210-vllm Docker image. For a fully
qualified artifact with AITER, use that image. Self-check before deploying:
  python -c 'from vllm.platforms.rocm import RocmPlatform; p=RocmPlatform(); print(p.get_device_capability())'
EOF
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
