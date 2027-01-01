# Maintainer: lucas007 <lucaszhou007@163.com>

# MayaEngine (mw00/MayaEngine, formerly mw00/project-maya) is the v2 unified
# C++ inference engine maya-core plus the maya_app application and six built-in
# model modules. This package builds the HIP backend pack for the build host's
# native AMD GPU(s) (override with MAYA_GPU_ARCHS) and installs the complete
# runtime tree under /usr/lib/maya-engine.
#
# Upstream v2 only supports signed per-user release installs; a distro package
# cannot reproduce that trust model. maya-engine-system-release.patch teaches
# maya_app to accept this packaged tree as an active release when the user
# data directory has no signed active_release.json of its own. A build-generated
# system-release.json pins the digests of maya-core, the HIP pack and the six
# model modules and is verified on every load. Models and settings stay in the
# user's XDG directories; the system tree itself is read-only.
#
# Dependencies use Arch virtual-package names (`rocm-hip-runtime`,
# `rocm-hip-sdk`) so either official extra/rocm-* or the local AUR
# rocm-gfx90a-bin package can satisfy them.
#
# Upstream publishes vX.Y.Z git tags. lilac follows the latest GitHub tag
# (tags API) and updates _tag; the source is the matching codeload archive
# and pkgver() prints that tag without the leading v.
pkgname=maya-engine-rocm-git
_tag=v2.0.0
pkgver=2.0.0
pkgrel=3
pkgdesc='MayaEngine unified local LLM runtime and dashboard (ROCm/HIP, 6 model modules)'
arch=('x86_64')
url='https://github.com/mw00/MayaEngine'
# HIP device linking (clang offload bundles) is broken by makepkg's default LTO
# LDFLAGS (-flto=auto): the pack links to an empty module missing its entry.
options=('!strip' '!lto' '!debug')
backup=('etc/maya-engine/maya.env')
install='maya-engine-rocm-git.install'
license=('MIT' 'Apache-2.0' 'LicenseRef-Qwen-Community-1.0' 'LicenseRef-Tencent-Hy-1.0' 'LicenseRef-MiniMax-Community-1.0' 'OFL-1.1')
depends=(
  'glibc'
  'libgcc'
  'libstdc++'
  # Virtual ROCm runtime capability (hip-runtime-amd official or rocm-gfx90a-bin).
  'rocm-hip-runtime'
  'python>=3.10'
)
makedepends=(
  'cmake'
  'ninja'
  'clang'
  'patchelf'
  # Virtual HIP toolchain capability (official rocm-hip-sdk or rocm-gfx90a-bin).
  'rocm-hip-sdk'
)
optdepends=(
  'python-cryptography: faster Ed25519 verification for signed release operations'
  'python-jinja: Jinja chat template rendering'
  'python-pillow: image inputs'
  'tk: graphical launcher and setup wizard'
)
conflicts=('project-maya-rocm-git' 'intelligentaviation-project-maya-rocm-git')
replaces=('project-maya-rocm-git')
source=(
  "maya-engine-$_tag.tar.gz::https://codeload.github.com/mw00/MayaEngine/tar.gz/refs/tags/$_tag"
  'maya-engine-system-release.patch'
  'maya-engine.sh'
  'maya-engine-gui.sh'
  'maya-engine.service'
  'maya-engine.sysusers'
  'maya-engine.env'
  'maya-engine-rocm-git.install'
)
b2sums=('SKIP'
        'ab98474597c2692c6820d8800287f698dfc1ad26fc7442faaffe37c11989e7bbc9a61314043fc900967e5191927c3287fc7f9fccbc2a4bfa37d6ed4a81353338'
        '4345dd0d8986653d740306043a197b49d2b5dd48a25bdd47451b8cc06c20629bf5b6b2c53f9ff6d0e73fca80fa9443cb22ecd8a84ef6464c3a4145ec719dcf48'
        '31035f1b288f3bf90377d39c17bc53244f98aedb3aea831b13b933ab118ce98f7a2202d10f06dd81b0011a008410e3f15d5598b48fd458e343ee063484110f42'
        '0d3bc192d4fe4f71db81ec7887a88ee8a6a56abeac19108098c8b02c958847c343a04991e558ad7070390c6e3f8fd2567ebc3be9316d63964b7287149f7124c7'
        'c71a2926467cbea15368f4ce21a1ea7b0ac9b5a7acdfe0c3c005888fa5b17ddaa876797d55028ca6fa3cfa1c6b2e02c2abe446ebb3a9b30ab06f9d0b263625d8'
        'a630e07278df3da00a5ead90f218e736c6f5ebd333a2dea7069ee5be6ccb3678e1aa787686cf63b0ef620ba4e273d6f92c51f828cf542d782d91b2652c267ecb'
        '00cf80b28cdb7cba6f8e793054a22b86a0ae373370b11b6443098439ff086f0849b2253ffaf69edf06ddfe0d6344f485d1a1ff8000675ccc63d845c475a39382')

pkgver() {
  printf '%s\n' "${_tag#v}"
}

prepare() {
  # codeload archives extract to MayaEngine-<version>; normalize the name.
  local _src
  for _src in "$srcdir"/MayaEngine-*; do
    [[ -d $_src ]] || continue
    mv "$_src" "$srcdir/maya-engine"
    break
  done
  cd "$srcdir/maya-engine"
  # Distribution-package active release support for maya_app (system-release.json).
  patch -Np1 -i "$srcdir/maya-engine-system-release.patch"
}

build() {
  cd "$srcdir/maya-engine"

  local _rocm_root='' _hipconfig='' _clangxx='' _v='' _c='' _p='' _ver='' _amdgpu='' _archs=''
  for _c in "$(command -v hipconfig 2>/dev/null)" /opt/rocm/bin/hipconfig /usr/bin/hipconfig; do
    if [[ -n $_c && -x $_c ]]; then _hipconfig=$_c; break; fi
  done
  if [[ -n ${ROCM_PATH:-} && -d $ROCM_PATH ]]; then
    _rocm_root=$ROCM_PATH
  elif [[ -n $_hipconfig ]] && _v=$("$_hipconfig" --rocmpath 2>/dev/null) && [[ -n $_v ]]; then
    _rocm_root=$_v
  else
    for _c in /opt/rocm /usr; do
      if [[ -x "$_c/bin/hipcc" ]]; then _rocm_root=$_c; break; fi
    done
  fi
  if [[ -z $_rocm_root || ! -d $_rocm_root ]]; then
    printf 'maya-engine-rocm-git: ROCm prefix not found (set ROCM_PATH or install rocm-hip-sdk)\n' >&2
    return 1
  fi
  for _c in "$_rocm_root/lib/llvm/bin/clang++" "$_rocm_root/llvm/bin/clang++" /usr/bin/clang++; do
    if [[ -x $_c ]]; then _clangxx=$_c; break; fi
  done
  if [[ -z $_clangxx ]]; then
    printf 'maya-engine-rocm-git: no HIP-enabled clang++ found under %s\n' "$_rocm_root" >&2
    return 1
  fi

  # Resolve target GPU architecture(s) at build time; never hardcode one.
  if [[ -n ${MAYA_GPU_ARCHS:-} ]]; then
    _archs=${MAYA_GPU_ARCHS// /;}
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
    if [[ -z $_amdgpu ]]; then
      for _p in /sys/class/kfd/kfd/topology/nodes/*/properties; do
        [[ -r $_p ]] || continue
        _ver=$(awk '$1 == "gfx_target_version" { print $2 }' "$_p")
        [[ -n $_ver && $_ver != 0 ]] || continue
        _amdgpu+="$(printf 'gfx%d%x%x\n' $((_ver / 10000)) $(((_ver / 100) % 100)) $((_ver % 100)))"$'\n'
      done
    fi
    if [[ -z $_amdgpu ]]; then
      printf 'maya-engine-rocm-git: no AMD GPU detected; set MAYA_GPU_ARCHS (e.g. gfx90a) and retry\n' >&2
      return 1
    fi
    _archs=$(printf '%s\n' "$_amdgpu" | sort -u | grep -v '^$' | paste -sd';' -)
  fi
  printf 'maya-engine-rocm-git: building HIP backend for %s\n' "$_archs"

  cmake -S . -B build -G Ninja \
    -DCMAKE_BUILD_TYPE=Release \
    -DMAYA_ENABLE_HIP=ON \
    -DMAYA_ENABLE_CUDA=OFF \
    -DMAYA_BUILD_TESTS=OFF \
    -DQ4_HIP_ARCHITECTURES="$_archs" \
    -DCMAKE_HIP_COMPILER="$_clangxx" \
    -DCMAKE_PREFIX_PATH="$_rocm_root" \
    -DCMAKE_HIP_COMPILER_ROCM_ROOT="$_rocm_root"
  cmake --build build --target maya-core
}

package() {
  cd "$srcdir/maya-engine"
  local _root="$pkgdir/usr/lib/maya-engine" _f
  install -d "$_root"
  install -Dm755 build/maya-core "$_root/maya-core"
  cp -a build/packs "$_root/"
  cp -a build/modules "$_root/"
  cp -a maya_app "$_root/"
  find "$_root/maya_app" -type d -name __pycache__ -prune -exec rm -rf -- {} +
  find "$_root/maya_app" -type f -name '*.pyc' -delete
  install -Dm644 VERSION "$_root/VERSION"

  # Drop the toolkit-baked RUNPATH from native artifacts; the ROCm libraries
  # resolve through the system dynamic linker configuration.
  patchelf --remove-rpath "$_root/maya-core"
  find "$_root/packs" "$_root/modules" -type f -name '*.so' -exec chmod 755 {} +
  find "$_root/packs" "$_root/modules" -type f -name '*.so' \
    -exec patchelf --remove-rpath {} +

  install -Dm755 "$srcdir/maya-engine.sh" "$pkgdir/usr/bin/maya"
  install -Dm755 "$srcdir/maya-engine-gui.sh" "$pkgdir/usr/bin/maya-gui"
  install -Dm644 "$srcdir/maya-engine.service" \
    "$pkgdir/usr/lib/systemd/system/maya-engine.service"
  install -Dm644 "$srcdir/maya-engine.sysusers" \
    "$pkgdir/usr/lib/sysusers.d/maya-engine.conf"
  install -Dm644 "$srcdir/maya-engine.env" \
    "$pkgdir/etc/maya-engine/maya.env"

  install -d "$pkgdir/usr/share/licenses/$pkgname"
  for _f in LICENSE LICENSE.deepseek-v41 LICENSE.hy4-flash LICENSE.minimax-m31 \
            LICENSE.qwen4 LICENSE.qwen-community-1.0 LICENSES.md NOTICE TRADEMARKS.md; do
    install -Dm644 "$_f" "$pkgdir/usr/share/licenses/$pkgname/$_f"
  done
  install -Dm644 maya-core/LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE.maya-core"
  install -Dm644 third_party/ggml/LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE.ggml"
  install -Dm644 third_party/exllamav3/LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE.exllamav3"
  install -Dm644 third_party/beellama.cpp/LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE.beellama.cpp"
  install -Dm644 maya_app/web/fonts/OFL.txt "$pkgdir/usr/share/licenses/$pkgname/OFL.txt"

  # Build the distribution system-release manifest consumed by the patch.
  python - "$_root" <<'PY'
import hashlib
import json
import pathlib
import sys

root = pathlib.Path(sys.argv[1])


def sha256(path: pathlib.Path) -> str:
    digest = hashlib.sha256()
    with path.open('rb') as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b''):
            digest.update(chunk)
    return digest.hexdigest()


version = (root / 'VERSION').read_text(encoding='utf-8').strip()
if not version:
    raise SystemExit('empty VERSION file')

packs = sorted(p.name for p in (root / 'packs').iterdir() if p.is_dir())
if not packs:
    raise SystemExit('no backend pack staged beside maya-core')
pack_shas = {}
for bid in packs:
    lib = root / 'packs' / bid / f'maya-backend-{bid}.so'
    if not lib.is_file() or lib.is_symlink():
        raise SystemExit(f'missing backend library for {bid}: {lib}')
    pack_shas[bid] = sha256(lib)

modules = {}
module_shas = {}
for entry in sorted((root / 'modules').iterdir()):
    if not entry.is_dir():
        continue
    manifest = json.loads((entry / 'manifest.json').read_text(encoding='utf-8'))
    mid = str(manifest.get('id') or '')
    if mid != entry.name or not mid:
        raise SystemExit(f'module id mismatch for {entry.name}')
    lib = entry / f'maya-model-{mid}.so'
    if not lib.is_file() or lib.is_symlink():
        raise SystemExit(f'missing module library for {mid}: {lib}')
    modules[mid] = str(manifest.get('module_version') or '')
    module_shas[mid] = sha256(lib)
expected = {'qwen4moe', 'ik2', 'nemochonk', 'glm53', 'ds4', 'hy4'}
if set(modules) != expected:
    raise SystemExit(f'unexpected production module set: {sorted(modules)}')

core = root / 'maya-core'
if not core.is_file() or core.is_symlink():
    raise SystemExit('missing maya-core executable')

doc = {
    'schema': 1,
    'system_release': True,
    'release_key': f'system-{version}',
    'version': version,
    'entrypoint': 'maya-core',
    'core_build_mode': 'modular',
    'builtin_models': [],
    'core_sha256': sha256(core),
    'packs': packs,
    'pack_sha256s': pack_shas,
    'modules': modules,
    'module_sha256s': module_shas,
}
(root / 'system-release.json').write_text(
    json.dumps(doc, indent=2, sort_keys=True) + '\n', encoding='utf-8')
PY
}

# vim:set ft=sh:
