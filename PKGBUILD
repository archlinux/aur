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
# Must match LLAMA_CPP_COMMIT in upstream setup.py. build() verifies this,
# because the vision/engine source stamps hash the same commit string.
_llama_commit=3cf03257f219afbe7334045ff7c6a06ac68c627d
pkgver=1.2.42
pkgrel=17
pkgdesc='Project Maya LLM inference server and dashboard (ROCm/HIP, host-native GPU target)'
arch=('x86_64')
url='https://github.com/mw00/project-maya'
# The tree is MIT except the Qwen4 engine (LicenseRef-Maya-Attribution-1.0,
# notice installed below), the bundled OFL font and third-party notices.
license=('MIT' 'LicenseRef-Maya-Attribution-1.0' 'OFL-1.1')
backup=('etc/project-maya/maya.env')
install="${pkgname}.install"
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
  "llama.cpp-$_llama_commit.zip::https://github.com/ggml-org/llama.cpp/archive/$_llama_commit.zip"
  'maya-rocm-wrapper.sh'
  'project-maya-state-dir.patch'
  'project-maya-hf-endpoint.patch'
  'project-maya.service'
  'project-maya.sysusers'
  'project-maya.tmpfiles'
  'project-maya.env'
)
sha512sums=('SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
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
  # Keep the code tree under /opt read-only: MAYA_STATE_DIR separates writable
  # configs, logs, calibrations and default models; the system Python is used
  # directly instead of creating a .venv under /opt.
  patch -Np1 -i "$srcdir/project-maya-state-dir.patch"
  # Let model downloads follow the standard HF_ENDPOINT mirror variable.
  patch -Np1 -i "$srcdir/project-maya-hf-endpoint.patch"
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

  # Build every engine target upstream knows about (maya.py's ENGINE_TARGETS,
  # plus the optional GLM HIP helper when CMake defines it). Parsing the list
  # avoids silently missing newly added families when upstream adds one.
  local _targets _llama_src _hip_bin _upstream_llama
  _targets=$(python3 - "$srcdir/project-maya/maya.py" "$srcdir/project-maya/CMakeLists.txt" <<'PY'
import ast, pathlib, sys
src = pathlib.Path(sys.argv[1]).read_text(encoding='utf-8')
targets = None
for node in ast.parse(src).body:
    if isinstance(node, ast.Assign) and any(getattr(t, 'id', None) == 'ENGINE_TARGETS' for t in node.targets):
        targets = list(ast.literal_eval(node.value))
        break
if not targets:
    raise SystemExit('ENGINE_TARGETS not found in maya.py')
cm = pathlib.Path(sys.argv[2]).read_text(encoding='utf-8')
if 'add_executable(maya-glm-helper ' in cm and 'maya-glm-helper' not in targets:
    targets.append('maya-glm-helper')
print(' '.join(targets))
PY
)
  [[ -n $_targets ]] || return 1
  printf 'project-maya-rocm-git: engine targets: %s\n' "$_targets"

  # Keep the downloaded llama.cpp source in sync with the upstream pin.
  _upstream_llama=$(python3 - "$srcdir/project-maya/setup.py" <<'PY'
import ast, pathlib, sys
src = pathlib.Path(sys.argv[1]).read_text(encoding='utf-8')
for node in ast.parse(src).body:
    if isinstance(node, ast.Assign) and any(getattr(t, 'id', None) == 'LLAMA_CPP_COMMIT' for t in node.targets):
        print(ast.literal_eval(node.value))
        break
PY
)
  if [[ -z $_upstream_llama || $_upstream_llama != "$_llama_commit" ]]; then
    printf 'project-maya-rocm-git: _llama_commit (%s) does not match upstream setup.py LLAMA_CPP_COMMIT (%s); update _llama_commit and the llama.cpp source entry in PKGBUILD\n' \
      "$_llama_commit" "${_upstream_llama:-missing}" >&2
    return 1
  fi
  local _upstream_cmake_llama
  _upstream_cmake_llama=$(python3 - "$srcdir/project-maya/CMakeLists.txt" <<'PY'
import pathlib, re, sys
cm = pathlib.Path(sys.argv[1]).read_text(encoding='utf-8')
tags = sorted(set(re.findall(r'GIT_TAG\s+([0-9a-f]{40})', cm)))
print(' '.join(tags))
PY
)
  if [[ $_upstream_cmake_llama != "$_llama_commit" ]]; then
    printf 'project-maya-rocm-git: CMakeLists.txt GIT_TAG (%s) does not match _llama_commit (%s)\n' \
      "${_upstream_cmake_llama:-missing}" "$_llama_commit" >&2
    return 1
  fi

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
  cmake --build build --target $_targets

  # Build stamp: record the architecture actually compiled for so maya.py
  # does not try to recompile the shipped engines at first setup. Written
  # here (not shipped as a static source file) because the target depends on
  # the build host's GPU.
  python - "$_archs" "$_rocm_root" "$_targets" > build/MAYA-BUILD.json <<'PY'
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
    'targets': sys.argv[3].split(),
}
json.dump(meta, sys.stdout, indent=1)
PY

  # Prebuild the multimodal image encoder (maya-vision) too. It lives in a
  # separate CMake project built against llama.cpp's mtmd at the pinned commit.
  _llama_src="$srcdir/llama.cpp-$_llama_commit"
  [[ -d $_llama_src ]] || {
    printf 'project-maya-rocm-git: llama.cpp source missing at %s\n' "$_llama_src" >&2
    return 1
  }
  python3 tools/vision/glm5next_patch.py "$_llama_src"
  python3 tools/vision/inkling2v_patch.py "$_llama_src"
  _hip_bin=$(dirname "$_clangxx")

  local _vision_cmake=(
    cmake -S tools/vision -B build-vision -G Ninja
    -DCMAKE_BUILD_TYPE=Release
    -DLLAMA_DIR="$_llama_src"
    -DMAYA_VISION_HIP=ON
    -DMAYA_VISION_CUDA=OFF
    -DMAYA_VISION_HIP_TARGETS="$_archs"
    -DAMDGPU_TARGETS="$_archs"
    -DCMAKE_HIP_ARCHITECTURES="$_archs"
    -DCMAKE_HIP_COMPILER="$_clangxx"
    -DCMAKE_PREFIX_PATH="$_rocm_root"
    -DCMAKE_HIP_COMPILER_ROCM_ROOT="$_rocm_root"
    -DCMAKE_EXE_LINKER_FLAGS=-no-pie
  )
  local _vision_env=(
    env
    "ROCM_PATH=$_rocm_root"
    "HIP_PATH=$_rocm_root"
    "HIP_PLATFORM=amd"
    "HIP_COMPILER=clang"
    "HIP_RUNTIME=rocclr"
    "PATH=$_hip_bin:$_rocm_root/bin:$PATH"
  )
  # Some ROCm/LLVM combinations crash while LTO-linking llama.cpp's
  # FlashAttention HIP kernels (seen on gfx90a). The vision encoder works
  # without them, so retry once with GGML_CUDA_FA=OFF in that case.
  "${_vision_env[@]}" "${_vision_cmake[@]}"
  if ! "${_vision_env[@]}" cmake --build build-vision --target maya-vision -j"$(nproc)"; then
    printf 'project-maya-rocm-git: vision build failed, retrying with GGML_CUDA_FA=OFF\n' >&2
    "${_vision_env[@]}" "${_vision_cmake[@]}" -DGGML_CUDA_FA=OFF
    "${_vision_env[@]}" cmake --build build-vision --target maya-vision -j"$(nproc)"
  fi

  # The source hash is filled in package() with setup.source_hash() itself;
  # this interim stamp only carries the architecture/backend metadata.
  python - "$_archs" "$_llama_src" > build-vision/MAYA-BUILD.json <<'PY'
import json, sys, time
meta = {
    'src': '',
    'archs': [a for a in sys.argv[1].split(';') if a],
    'llama': sys.argv[2],
    'backend': 'hip',
    'date': time.strftime('%Y-%m-%d %H:%M'),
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
  # Verify the packaged patch keeps writable state outside the read-only tree.
  local _state
  _state=$(mktemp -d)
  MAYA_STATE_DIR=$_state python - <<'PY'
import json, pathlib, sys
root = pathlib.Path.cwd()
sys.path[:0] = [str(root), str(root / 'tools')]
import setup as S, maya
from serve import server as SV, models, model_pull
state = pathlib.Path(S.STATE)
assert state != root
S.ensure_state()
assert (state / 'data').is_dir()
assert maya.state_root() == state and maya.default_models_dir() == state / 'models'
cfg = state / 'maya-check-hip.json'
cfg.write_text(json.dumps({'port': 8080}), encoding='utf-8')
assert maya.configs()[0] == cfg
script = maya.write_run_script(cfg, 8080)
assert script.parent == state and 'MAYA_SH=1' in script.read_text(encoding='utf-8')
assert SV.STATE == state and SV.HY4_LANE_FILE.parent == state / 'data'
assert models._default_models_dir(state) == state / 'models'
assert model_pull.SU.STATE == state
PY
  rm -rf "$_state"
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
      --exclude=build-vision \
      --exclude=tests --exclude=bench --exclude=ref \
      --exclude=__pycache__ --exclude='*.pyc' \
      -cf - . | tar -C "$_root" -xf -

  # Compiled HIP engines live where maya.py's HIP backend expects them
  # (build-hip/), with the stamp that records source and architecture.  A
  # build/ symlink keeps code paths that look at the default folder working.
  local _engines
  mapfile -t _engines < <(python3 -c 'import json,sys; print("\n".join(json.load(open(sys.argv[1]))["targets"]))' build/MAYA-BUILD.json)
  install -d "$_root/build-hip"
  for t in "${_engines[@]}"; do
    install -Dm755 "build/$t" "$_root/build-hip/$t"
  done
  ln -s build-hip "$_root/build"
  # ROCm clang bakes its clang-resource-dir into RUNPATH; the libraries
  # resolve from the ROCm prefix's lib dir (ld.so.conf.d). Drop stale paths.
  for t in "${_engines[@]}"; do
    patchelf --remove-rpath "$_root/build-hip/$t"
  done
  install -Dm644 build/MAYA-BUILD.json "$_root/build-hip/MAYA-BUILD.json"

  # Prebuilt image encoder and its build stamp, so setup never compiles it
  # into the read-only /opt tree at model download time.
  install -Dm755 build-vision/bin/maya-vision "$_root/build-vision/bin/maya-vision"
  install -Dm644 build-vision/MAYA-BUILD.json "$_root/build-vision/MAYA-BUILD.json"
  patchelf --remove-rpath "$_root/build-vision/bin/maya-vision"
  # Use upstream's own setup.source_hash() for both stamps, over the installed
  # tree. That way ENGINE_SOURCES, the hash algorithm or the llama.cpp commit
  # string changing upstream cannot drift out of sync with PKGBUILD. -B keeps
  # Python from writing __pycache__ with the absolute $pkgdir path.
  PYTHONDONTWRITEBYTECODE=1 python3 -B - "$_root" <<'PY'
import json, pathlib, sys
root = pathlib.Path(sys.argv[1])
sys.path[:0] = [str(root), str(root / 'tools')]
import setup as S
for rel, parts in (
    ('build-hip/MAYA-BUILD.json', S.ENGINE_SOURCES),
    ('build-vision/MAYA-BUILD.json', ('tools/vision',)),
):
    p = root / rel
    meta = json.loads(p.read_text())
    meta['src'] = S.source_hash(parts)
    meta['llama'] = ''
    p.write_text(json.dumps(meta, indent=1) + '\n')
PY

  # Generate the env-config -> CLI-option map from maya.py's argparse
  # definitions so the launcher does not duplicate upstream's option list.
  # MAYA_FOO_BAR maps to --foo-bar; the three lists distinguish value options,
  # boolean switches and nargs='?' optional-value options (--export-bench).
  # Also keep the curated env template and append any parsed option missing
  # from it, so new upstream flags still appear in the installed defaults.
  install -d "$pkgdir/usr/lib/project-maya" "$pkgdir/etc/project-maya"
  python - "$_root/maya.py" "$srcdir/project-maya.env" \
            "$pkgdir/usr/lib/project-maya/maya-cli-options" \
            "$pkgdir/etc/project-maya/maya.env" <<'PY'
import ast, pathlib, re, sys
source_path, template_path, map_path, env_path = map(pathlib.Path, sys.argv[1:5])
calls = []
for node in ast.walk(ast.parse(source_path.read_text(encoding="utf-8"))):
    if not (isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)
            and node.func.attr == "add_argument"):
        continue
    opts = [a.value for a in node.args
            if isinstance(a, ast.Constant) and isinstance(a.value, str)
            and a.value.startswith("--")]
    if opts:
        calls.append((node, opts))
calls.sort(key=lambda item: item[0].lineno)
value_vars, bool_vars, optional_vars = [], [], []
for node, opts in calls:
    kw = {k.arg: k.value for k in node.keywords}
    action = kw.get("action")
    action = action.value if isinstance(action, ast.Constant) else None
    nargs = kw.get("nargs")
    nargs = nargs.value if isinstance(nargs, ast.Constant) else None
    # Repeatable flags (--env) are expressed via MAYA_ENV or MAYA_ARGS instead.
    if action in ("append", "append_const", "count", "store_const",
                  "store_false", "help", "version"):
        continue
    for opt in opts:
        if not re.fullmatch(r"--[a-z0-9]+(?:-[a-z0-9]+)*", opt):
            sys.exit(f"unsupported option name for env mapping: {opt}")
        var = "MAYA_" + opt[2:].upper().replace("-", "_")
        if action == "store_true":
            bool_vars.append(var)
        elif nargs == "?":
            optional_vars.append(var)
        else:
            value_vars.append(var)
if not value_vars or not bool_vars or not optional_vars:
    sys.exit("argparse option extraction produced incomplete lists")
map_path.write_text(
    f"MAYA_CLI_VALUE_VARS='{' '.join(value_vars)}'\n"
    f"MAYA_CLI_BOOL_VARS='{' '.join(bool_vars)}'\n"
    f"MAYA_CLI_OPTIONAL_VARS='{' '.join(optional_vars)}'\n",
    encoding="utf-8")

template = template_path.read_text(encoding="utf-8")
documented = set(re.findall(r"(?m)^\s*#?\s*(MAYA_[A-Z0-9_]+)=", template))
kinds = [(name, "value") for name in value_vars]
kinds += [(name, "optional value/path") for name in optional_vars]
kinds += [(name, "boolean switch") for name in bool_vars]
missing = [(name, kind) for name, kind in kinds if name not in documented]
if missing:
    extra = [
        "",
        "# ---------------------------------------------------------------------------",
        "# Added automatically from maya.py's argparse options at package build time",
        "# (upstream options not yet covered by the curated template above).",
        "# ---------------------------------------------------------------------------",
    ]
    for name, kind in missing:
        flag = "--" + name[5:].lower().replace("_", "-")
        extra.append(f"# {flag} ({kind}); see `maya --help`")
        extra.append(f"# {name}=")
    template = template.rstrip("\n") + "\n" + "\n".join(extra) + "\n"
    print("project-maya.env: added missing options:", " ".join(n for n, _ in missing))
env_path.write_text(template, encoding="utf-8")
PY
  chmod 0644 "$pkgdir/usr/lib/project-maya/maya-cli-options" \
              "$pkgdir/etc/project-maya/maya.env"

  # Global launcher (system Python, no .venv under /opt). The system service
  # and manual launches use a writable MAYA_STATE_DIR; project-maya.service
  # calls this same command.
  install -Dm755 "$srcdir/maya-rocm-wrapper.sh" "$pkgdir/usr/bin/maya"
  install -Dm644 "$srcdir/project-maya.service" \
    "$pkgdir/usr/lib/systemd/system/project-maya.service"
  install -Dm644 "$srcdir/project-maya.sysusers" \
    "$pkgdir/usr/lib/sysusers.d/project-maya.conf"
  install -Dm644 "$srcdir/project-maya.tmpfiles" \
    "$pkgdir/usr/lib/tmpfiles.d/project-maya.conf"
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
