# Maintainer: lucas007 <lucaszhou007@163.com>
#
# Project Maya - a local LLM inference server (OpenAI/Anthropic-compatible API
# and the web dashboard at /) with C++ engines. This package builds the HIP
# engines for the build host's NATIVE AMD GPU and installs the complete Maya
# tree under /opt/project-maya, which is where maya.py and serve/server.py
# expect their sources, data and build/ output to live (upstream's setup never
# installs system-wide and CMake has no install() rules).
#
# The upstream release tag is pinned for reproducibility; lilac moves it
# forward when a new GitHub release appears (the _tag diff line satisfies
# the AUR -git gate). The source is the release tarball from codeload.
#
# GPU architecture is NOT pinned: AUR users build from source on their own
# machine, so build() detects the local AMD card with amdgpu-arch (or sysfs)
# and compiles only for that target. Set MAYA_GPU_ARCHS in the build
# environment to override detection (e.g. cross-build or a headless builder):
#   MAYA_GPU_ARCHS='gfx1100;gfx1201' makepkg
# The same override is what lets lilac validate the package in a chroot.
#
# GPU stack: declare the distribution's generic ROCm names so any ROCm
# installation providing them works. The dashboard itself is pure Python and
# is tested without a GPU; no model weights are bundled.
pkgname=project-maya-rocm-git
_tag=v1.2.42
pkgver=1.2.42
pkgrel=3
pkgdesc='Project Maya LLM inference server and dashboard (ROCm/HIP, host-native GPU target)'
arch=('x86_64')
url='https://github.com/mw00/project-maya'
# The tree is MIT except the Qwen4 engine (LicenseRef-Maya-Attribution-1.0,
# notice installed below), the bundled OFL font and third-party notices.
license=('MIT' 'LicenseRef-Maya-Attribution-1.0' 'OFL-1.1')
depends=(
  # Generic ROCm runtime/libraries from the official Arch repositories (or
  # any vendor stack providing the same names).
  'rocm-hip-runtime'
  'hipblas'
  'hipblaslt'
  'glibc'
  'libgcc'
  'libstdc++'
  # Dashboard / API server (serve/server.py, maya.py, serve/frontend.py).
  'python>=3.10'
  'python-jinja'
  'python-regex'
  'python-numpy'
  'python-yaml'
  'python-tqdm'
  'python-requests'
  'python-pillow'
  'python-psutil'
  'python-jsonschema'
)
# clang ships /usr/bin/amdgpu-arch, used for native GPU detection.
# git is still needed at build time: upstream CMake FetchContent clones
# strata_llamacpp even when our own source comes from a release tarball.
makedepends=('git' 'cmake' 'ninja' 'patchelf' 'rocm-hip-sdk' 'clang')
# The engine links a lot of HIP code; LTO across HIP/C++ objects is fragile.
options=('strip' '!lto' '!debug')
source=(
  "project-maya-$_tag.tar.gz::https://codeload.github.com/mw00/project-maya/tar.gz/refs/tags/$_tag"
  'maya-rocm-wrapper.sh'
)
sha512sums=('SKIP'
            'SKIP')

pkgver() {
  # The pinned tag is the version (v1.2.19 -> 1.2.19). A release tarball has
  # no .git directory, so git describe is not available here.
  printf '%s\n' "${_tag#v}"
}

prepare() {
  # GitHub's tag tarball extracts to project-maya-<version>; normalize the
  # directory name so build()/check()/package() keep using $srcdir/project-maya.
  local _src
  for _src in "$srcdir"/project-maya-*; do
    [[ -d $_src ]] || continue
    mv "$_src" "$srcdir/project-maya"
    break
  done
  cd "$srcdir/project-maya"
  # Nothing to patch; upstream sources build as-is with the flags in build().
  :
}

build() {
  cd "$srcdir/project-maya"
  # Resolve the ROCm prefix and HIP compiler from the toolchain itself --
  # never hardcode /opt/rocm. Different ROCm packages install to different
  # prefixes (AMD stacks use /opt/rocm, NVIDIA's HIP stack uses /usr), and
  # their clang lives in different subdirectories. ROCM_PATH is the canonical
  # override; otherwise ask hipconfig (shipped by hip-runtime-amd), then fall
  # back to the hipcc found on PATH. hipconfig/hipcc answer from an absolute
  # path even when they are not on PATH, so no profile.d sourcing is needed.
  local _hipcc _hipconfig _rocm_root _clangxx _archs _amdgpu _ver _c _p
  _hipcc=$(command -v hipcc 2>/dev/null || true)
  _hipconfig=$(command -v hipconfig 2>/dev/null || true)
  if [[ -z $_hipcc && -n $_hipconfig ]]; then
    _hipcc="$(dirname "$_hipconfig")/hipcc"
  fi
  # ROCM_PATH wins; else the hipconfig found on PATH; else well-known prefixes.
  # Nothing about /opt/rocm is assumed until those probes fail.
  if [[ -n ${ROCM_PATH:-} ]]; then
    _rocm_root=$ROCM_PATH
  elif [[ -n $_hipconfig ]] && _v=$("$_hipconfig" --rocmpath 2>/dev/null) && [[ -n $_v ]]; then
    _rocm_root=$_v
  elif [[ -n $_hipcc ]]; then
    _rocm_root=$(dirname "$(dirname "$_hipcc")")
  else
    for _c in /opt/rocm/bin/hipconfig /usr/bin/hipconfig; do
      [[ -x $_c ]] && { _hipconfig=$_c; break; }
    done
    if [[ -n $_hipconfig ]] && _v=$("$_hipconfig" --rocmpath 2>/dev/null) && [[ -n $_v ]]; then
      _rocm_root=$_v
    else
      for _c in /opt/rocm/bin/hipcc /usr/bin/hipcc; do
        [[ -x $_c ]] && { _rocm_root=$(dirname "$(dirname "$_c")"); _hipcc=$_c; break; }
      done
    fi
  fi
  [[ -n ${_rocm_root:-} && -d $_rocm_root ]] || {
    printf 'project-maya-rocm-git: ROCm prefix not found (set ROCM_PATH or install rocm-hip-sdk)\n' >&2
    return 1
  }
  # If hipconfig was not on PATH, look for it under the resolved prefix.
  if [[ -z $_hipconfig && -x "$_rocm_root/bin/hipconfig" ]]; then
    _hipconfig="$_rocm_root/bin/hipconfig"
  fi
  # The HIP-enabled clang can be reported by hipconfig, or found under the
  # prefix in either layout ($prefix/lib/llvm/bin, $prefix/llvm/bin, /usr/bin).
  _clangxx=
  # hipconfig --hipclangpath is AMD-only; on the NVIDIA HIP stack it returns
  # empty and the loop below falls through to /usr/bin/clang++.
  if [[ -n $_hipconfig ]]; then
    _v=$("$_hipconfig" --hipclangpath 2>/dev/null) && [[ -n $_v ]] && _clangxx="$_v/clang++"
  fi
  for _c in "$_clangxx" "$_rocm_root/lib/llvm/bin/clang++" \
            "$_rocm_root/llvm/bin/clang++" /usr/bin/clang++; do
    [[ -n $_c && -x $_c ]] && { _clangxx=$_c; break; }
  done
  [[ -x $_clangxx ]] || {
    printf 'project-maya-rocm-git: no HIP-enabled clang++ found under %s\n' "$_rocm_root" >&2
    return 1
  }

  # Resolve the target architecture(s) at build time -- never bake one into
  # the PKGBUILD. Explicit override wins; otherwise ask ROCm's amdgpu-arch,
  # then fall back to the same KFD sysfs formula the upstream setup uses.
  if [[ -n ${MAYA_GPU_ARCHS:-} ]]; then
    _archs=${MAYA_GPU_ARCHS// /;}          # accept spaces or semicolons
  else
    for _c in "$(dirname "$_clangxx")/amdgpu-arch" \
              "$_rocm_root/lib/llvm/bin/amdgpu-arch" \
              "$_rocm_root/bin/amdgpu-arch" \
              "$(command -v amdgpu-arch 2>/dev/null || printf /usr/bin/amdgpu-arch)"; do
      if [[ -x $_c ]] && _v=$("$_c" 2>/dev/null) && [[ -n $_v ]]; then
        _amdgpu=$_v
        break
      fi
    done
    if [[ -z ${_amdgpu:-} ]]; then
      # /sys/class/kfd/.../properties: gfx_target_version 110000 -> gfx1100
      for _p in /sys/class/kfd/kfd/topology/nodes/*/properties; do
        [[ -r $_p ]] || continue
        _ver=$(awk '$1 == "gfx_target_version" { print $2 }' "$_p")
        [[ -n $_ver && $_ver != 0 ]] || continue
        _amdgpu+="$(printf 'gfx%d%x%x\n' $((_ver / 10000)) $(((_ver / 100) % 100)) $((_ver % 100)))"
      done
    fi
    if [[ -z ${_amdgpu:-} ]]; then
      printf 'project-maya-rocm-git: no AMD GPU detected; set MAYA_GPU_ARCHS (e.g. gfx1100) and retry\n' >&2
      return 1
    fi
    _archs=$(printf '%s\n' "$_amdgpu" | sort -u | grep -v '^$' | paste -sd';' -)
  fi
  printf 'project-maya-rocm-git: building HIP engines for %s\n' "$_archs"

  # Mirrors maya.py's own HIP compile invocation (compile_engine_hip):
  # portable/AVX2 ggml baseline, MMQ prefill path required for the HIP build,
  # native IQ expert kernels, tests off (the test suite is run separately in
  # check() with the CPU-only build).
  cmake -S . -B build -G Ninja \
    -DCMAKE_BUILD_TYPE=Release \
    -DMAYA_ENABLE_HIP=ON \
    -DMAYA_ENABLE_CUDA=OFF \
    -DMAYA_PREFILL_MMQ=ON \
    -DMAYA_NATIVE_EXPERTS=ON \
    -DMAYA_BUILD_TESTS=OFF \
    -DMAYA_PORTABLE=ON \
    -DCMAKE_HIP_ARCHITECTURES="$_archs" \
    -DQ4_HIP_ARCHITECTURES="$_archs" \
    -DCMAKE_HIP_COMPILER="$_clangxx" \
    -DCMAKE_PREFIX_PATH="$_rocm_root" \
    -DCMAKE_HIP_COMPILER_ROCM_ROOT="$_rocm_root"
  cmake --build build --target maya maya-ds4 maya-mm3 maya-hy4 maya-ik2 \
    maya-ling maya-qwen4moe

  # Build stamp: record the architecture actually compiled for so maya.py
  # does not try to recompile the shipped engines at first setup. Written
  # here (not shipped as a static source file) because the target depends on
  # the build host's GPU.
  python - "$_archs" "$_rocm_root" > build/MAYA-BUILD.json <<'PY'
import json, sys
archs = [a for a in sys.argv[1].split(';') if a]
root = sys.argv[2]
meta = {
    'backend': 'hip',
    'archs': archs,
    'rocm': root,
    'gpu_ids': [],
    'llama': '',
    'lib_dirs': [root + '/lib'],
    'date': 'package build',
    'targets': ['maya', 'maya-ds4', 'maya-mm3', 'maya-hy4',
                'maya-ik2', 'maya-ling', 'maya-qwen4moe'],
}
json.dump(meta, sys.stdout, indent=1)
PY
}

check() {
  cd "$srcdir/project-maya"
  # No GPU: run the dashboard/API test suite against the mock engine and a
  # CPU-only Qwen4 engine build. The server's --engine mock path covers all
  # web/API endpoints without a model or a GPU.
  python -m unittest serve.test_dashboard -v
  cmake -S . -B build-cpu-check -G Ninja \
    -DCMAKE_BUILD_TYPE=Release \
    -DMAYA_QWEN4MOE_ONLY=ON \
    -DMAYA_BUILD_TESTS=OFF
  cmake --build build-cpu-check --target maya-qwen4moe
}

package() {
  cd "$srcdir/project-maya"

  # The whole flat source tree is needed at runtime: serve/ (dashboard/API),
  # tools/ (pack builders), data/ (expert profiles), cmake/ and src/ (for the
  # source stamp, so the setup does not try to recompile the shipped engines).
  # Exclude build trees, tests, benchmarks and git metadata from the install.
  local _root="$pkgdir/opt/project-maya"
  install -d "$_root"
  # Also skip __pycache__: bytecode embeds the absolute build path ($pkgdir).
  tar --exclude=.git --exclude=build --exclude=build-cpu-check \
      --exclude=tests --exclude=bench --exclude=ref \
      --exclude=__pycache__ --exclude='*.pyc' \
      -cf - . | tar -C "$_root" -xf -

  # Compiled HIP engines live at the path maya.py expects (build/), with the
  # stamp that records which source/architecture they were built for.
  install -d "$_root/build"
  for t in maya maya-ds4 maya-mm3 maya-hy4 maya-ik2 maya-ling maya-qwen4moe; do
    install -Dm755 "build/$t" "$_root/build/$t"
  done
  # ROCm clang bakes its clang-resource-dir into RUNPATH; the libraries
  # resolve from the ROCm prefix's lib dir (ld.so.conf.d). Drop stale paths.
  patchelf --remove-rpath "$_root"/build/{maya,maya-ds4,maya-mm3,maya-hy4,maya-ik2,maya-ling,maya-qwen4moe}
  install -Dm644 build/MAYA-BUILD.json "$_root/build/MAYA-BUILD.json"

  # Digest of the sources the engines were built from (S.source_hash in
  # setup.py): prevents maya.py from trying to rebuild them at setup time.
  # A mismatch only triggers a local rebuild, never breaks the installation.
  python - "$_root" "build/MAYA-BUILD.json" <<'PY'
import hashlib, json, pathlib, sys
root = pathlib.Path(sys.argv[1])
p = root / sys.argv[2]
# Mirrors setup.py's source_hash(ENGINE_SOURCES) without importing setup.py
# (importing it would leave a __pycache__ with the absolute $pkgdir path).
h = hashlib.sha256(b'3cf03257f219afbe7334045ff7c6a06ac68c627d')
for part in ('CMakeLists.txt', 'cmake', 'src', 'include', 'third_party/ggml'):
    base = root / part
    files = [base] if base.is_file() else sorted(x for x in base.rglob('*') if x.is_file())
    for f in files:
        h.update(f.relative_to(root).as_posix().encode() + b'\0'
                 + f.read_bytes().replace(b'\r\n', b'\n'))
meta = json.loads(p.read_text())
meta['src'] = h.hexdigest()[:16]
p.write_text(json.dumps(meta, indent=1) + '\n')
PY

  # System-wide launcher. The web dashboard/API can also be started directly:
  #   /opt/project-maya/.venv/bin/python /opt/project-maya/serve/server.py \
  #     --engine mock --port 8095
  install -Dm755 "$srcdir/maya-rocm-wrapper.sh" "$pkgdir/usr/bin/maya"
  install -d "$pkgdir/usr/share/licenses/$pkgname"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 LICENSE.qwen4 "$pkgdir/usr/share/licenses/$pkgname/LICENSE.qwen4"
  install -Dm644 LICENSE.hy4-flash "$pkgdir/usr/share/licenses/$pkgname/LICENSE.hy4-flash"
  install -Dm644 LICENSE.deepseek-v41 "$pkgdir/usr/share/licenses/$pkgname/LICENSE.deepseek-v41"
  install -Dm644 LICENSE.minimax-m31 "$pkgdir/usr/share/licenses/$pkgname/LICENSE.minimax-m31"
  install -Dm644 LICENSE.qwen-community-1.0 \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE.qwen-community-1.0"
  install -Dm644 LICENSES.md "$pkgdir/usr/share/licenses/$pkgname/LICENSES.md"
  install -Dm644 src/qwen4moe/LICENSE \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE.qwen4moe"
  install -Dm644 serve/web/fonts/OFL.txt \
    "$pkgdir/usr/share/licenses/$pkgname/OFL.txt"
}
