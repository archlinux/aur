# Maintainer: lucas007 <lucaszhou007@163.com>
#
# Plasm (pl.asm) is an AI inference engine written in native x86-64 and AMD
# GPU assembly. It runs over Linux /dev/kfd PM4 queues (and, separately, from
# bare-metal UEFI). Upstream has no install target and no git tags, so this
# package pins a commit, installs the verified source tree under /usr/lib/plasm
# and ships the engine binaries built here.
#
# Build scope is selected from the build host's AMD GPU: only the matching
# upstream arch/ target is assembled and verified. Detection uses ROCm's
# amdgpu-arch (or KFD sysfs), with PLASM_GPU_ARCHS as an explicit override
# for headless/cross builds. Users therefore get engines for their own card.
# Note: upstream RDNA targets currently fail on Arch's gcc 16 (AVX-512
# always_inline intrinsics / k_qsa_attn verifier); no patches are applied.
#
# The ROCm dependency is declared through the generic Arch virtual name
# rocm-core (provided by the official stack and by local gfx90a bundles);
# rocm-llvm supplies llvm-objdump/llvm-mc at build time. No GPU is needed
# to build -- make verify-* only assembles, statically verifies and links.
pkgname=plasm-rocm-git
_commit=de744f4b87ecb05652469c3514d5b45bf6d09489
pkgver=r189.gde744f4
pkgrel=1
pkgdesc='Plasm (pl.asm) native-assembly AI inference engines for AMD CDNA GPUs'
arch=('x86_64')
url='https://github.com/ROCm/plasm'
license=('MIT')
depends=(
  'rocm-core'
  'python'
  'python-numpy'
)
makedepends=('git' 'nasm' 'rocm-llvm')
options=('!debug' '!lto')
source=("plasm::git+https://github.com/ROCm/plasm.git#commit=$_commit")
sha512sums=('SKIP')

pkgver() {
  cd "$srcdir/plasm"
  # Upstream has no tags; use commit count + short sha so versions increase
  # monotonically as lilac advances _commit on the default branch.
  printf 'r%s.g%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

build() {
  cd "$srcdir/plasm"
  # Makefile defaults to /opt/rocm/llvm/bin; resolve an existing ROCm LLVM
  # prefix so both the official Arch layout and AMD bundles work.
  local _llvm=${LLVM:-/opt/rocm/llvm/bin} _c _v _p _ver _arch _seen _dup
  local -a _detected=() _targets=()
  if [[ ! -x $_llvm/llvm-objdump ]]; then
    for _c in /opt/rocm/lib/llvm/bin /usr/lib/llvm/bin /usr/bin; do
      if [[ -x $_c/llvm-objdump ]]; then
        _llvm=$_c
        break
      fi
    done
  fi
  if [[ ! -x $_llvm/llvm-objdump ]]; then
    printf 'plasm-rocm-git: llvm-objdump not found (install rocm-llvm)\n' >&2
    return 1
  fi

  # Explicit override wins; otherwise ask the ROCm toolchain, then KFD sysfs.
  if [[ -n ${PLASM_GPU_ARCHS:-} ]]; then
    read -r -a _detected <<< "${PLASM_GPU_ARCHS//,/ }"
  else
    for _c in "$_llvm/amdgpu-arch" /opt/rocm/bin/amdgpu-arch \
              /usr/bin/amdgpu-arch; do
      [[ -x $_c ]] || continue
      while read -r _v; do
        [[ -n $_v ]] && _detected+=("$_v")
      done < <("$_c" 2>/dev/null)
      [[ ${#_detected[@]} -gt 0 ]] && break
    done
    if [[ ${#_detected[@]} -eq 0 ]]; then
      for _p in /sys/class/kfd/kfd/topology/nodes/*/properties; do
        [[ -r $_p ]] || continue
        _ver=$(awk '$1 == "gfx_target_version" { print $2 }' "$_p")
        [[ -n $_ver && $_ver != 0 ]] || continue
        # 90010 -> gfx90a, 110000 -> gfx1100 (same formula as upstream).
        _detected+=("$(printf 'gfx%d%x%x\n' $((_ver / 10000)) \
          $(((_ver / 100) % 100)) $((_ver % 100)))")
      done
    fi
  fi
  [[ ${#_detected[@]} -gt 0 ]] || {
    printf 'plasm-rocm-git: no AMD GPU detected; set PLASM_GPU_ARCHS (e.g. gfx90a)\n' >&2
    return 1
  }

  # Validate against upstream's arch/ directories, apply the RDNA3 alias,
  # and deduplicate. Record the result for package().
  for _arch in "${_detected[@]}"; do
    case $_arch in
      gfx1101|gfx1102) _arch=gfx1100 ;;
    esac
    if [[ ! -d arch/$_arch ]]; then
      printf 'plasm-rocm-git: unsupported AMD architecture: %s\n' "$_arch" >&2
      return 1
    fi
    _dup=0
    for _seen in "${_targets[@]}"; do
      [[ $_seen == "$_arch" ]] && { _dup=1; break; }
    done
    [[ $_dup -eq 1 ]] && continue
    _targets+=("$_arch")
  done
  printf '%s\n' "${_targets[@]}" > "$srcdir/plasm-arches"
  printf 'plasm-rocm-git: building native targets: %s\n' "${_targets[*]}"
  for _arch in "${_targets[@]}"; do
    make -j"$(nproc)" LLVM="$_llvm" "verify-$_arch" || return 1
  done
}

check() {
  cd "$srcdir/plasm"
  # CPU-only reference tests (no GPU, no model weights needed).
  #
  # Upstream r188 turned `make test-cpu` into a superset that also runs the
  # toolchain-internal suites (toolchain/verify/tests/test_amdgpu_verify.py
  # and test_kbundle.py, hotswap/tests/test_hotswap_core.py and the hotswap
  # make targets). Those are written against AMD's internal LLVM: e.g.
  # test_amdgpu_verify.py expects a gfx1250 tensor_load_to_lds stream with
  # register-group operands to decode cleanly, while every objdump that
  # exists as a package (Arch llvm 23, Arch rocm-llvm 10.2, the AMD ROCm
  # 10.2.0 bundle) prints that opcode as raw data -- the internal suites
  # cannot pass here. Run the toolchain-supported subset instead; build()
  # still verifies the produced gfx90a kernels through the same verifier.
  make -j"$(nproc)" -C serving test || return 1
  make -j"$(nproc)" -C baremetal test-gpuvm || return 1
  python3 -I toolchain/verify/tests/test_x86_call_clobber.py || return 1
  ( cd arch/gfx1151/tests/qwen4ctx && \
      for _t in test_*_cpu.py; do python3 -I "$_t" || exit 1; done ) || return 1
  ( cd arch/gfx1100/tests/qwen4ctx && \
      for _t in test_*_cpu.py; do python3 -I "$_t" || exit 1; done ) || return 1
  bash arch/gfx1100/engines/qwen4ctx/pf_gemm/tests/run_cpu_checks.sh quick \
    || return 1
}

package() {
  cd "$srcdir/plasm"
  # The engines need their per-arch tree (ISA macros, verifiers, runtime
  # includes and build/ outputs) plus the shared serving/toolchain sources.
  # Only the GPU architectures selected in build() are shipped; test scripts
  # and the optional OpenAI proxy (transformers/jinja/orjson) are omitted so
  # the package does not claim heavy optional deps.
  local -a _arch_dirs=() _targets=()
  mapfile -t _targets < "$srcdir/plasm-arches"
  local _arch
  for _arch in "${_targets[@]}"; do
    _arch_dirs+=("arch/$_arch")
  done
  install -d "$pkgdir/usr/lib/plasm"
  tar \
    --exclude=__pycache__ --exclude='*.pyc' --exclude='*.o' \
    --exclude='test_*.py' --exclude='*_test.py' \
    --exclude='serving/openai_proxy.py' \
    -cf - \
    Makefile pyproject.toml LICENSE README.md \
    "${_arch_dirs[@]}" \
    toolchain serving tools baremetal docs \
    | tar -C "$pkgdir/usr/lib/plasm" -xf -

  install -Dm644 LICENSE \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md \
    "$pkgdir/usr/share/doc/$pkgname/README.md"
}
