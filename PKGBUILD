# Maintainer: lucas007 <lucaszhou007@163.com>
#
# Unsloth's llama.cpp fork, upstream prebuilt ROCm bundle (nothing compiled
# locally). The release publishes one app-*.tar.gz per GPU family; this
# reads the local GPU architecture and pulls the matching bundle, so the
# package follows whatever card the machine has instead of hardcoding a
# target. Detection order: GFX_ARCH env > amdgpu-arch > ./.gfx-arch (local
# override file, not shipped: only for builders whose chroot cannot see the
# GPU, e.g. without the aur-x86_64-gfx90a-gpu wrapper's device binds) > KFD
# sysfs topology. The
# bundle is self-contained: it ships its own rocblas/hsa/hipblaslt libraries
# next to the binaries and runs with RUNPATH=$ORIGIN, so it does not use the
# system ROCm runtime.
# Installed under /usr/lib/unsloth/llama.cpp so Studio can find it via
# UNSLOTH_LLAMA_CPP_PATH. Provides the same virtual name as the -git
# package; both conflict, and this one sorts first for provider prompts.

pkgname=unsloth-llama.cpp-rocm-bin
pkgver=b13683.mix.249bb36
_commit='b13683-mix-249bb36'
pkgrel=1
# namcap sources the PKGBUILD under `bash -r`, where exec'ing by path, PATH
# lookups and redirections are unavailable; skip detection there so it can
# still lint the metadata. Real makepkg (host and chroot) is unrestricted.
_restricted=''
case "$-" in
  *r*) _restricted=1 ;;
esac
if [ -z "$_restricted" ]; then
: "${ROCM_PATH:=/opt/rocm}"
_amdgpu_arch="$ROCM_PATH/llvm/bin/amdgpu-arch"
[ -x "$_amdgpu_arch" ] || _amdgpu_arch=amdgpu-arch
if [ -z "${GFX_ARCH:-}" ]; then
  GFX_ARCH="$("$_amdgpu_arch" 2>/dev/null | head -n1)"
fi
if [ -z "${GFX_ARCH:-}" ] && [ -f ./.gfx-arch ]; then
  GFX_ARCH="$(<./.gfx-arch)"
fi
if [ -z "${GFX_ARCH:-}" ]; then
  _ver=''
  for _props in /sys/class/kfd/kfd/topology/nodes/*/properties; do
    _v=$(awk '$1 == "gfx_target_version" { print $2; exit }' "$_props" 2>/dev/null)
    [ -n "$_v" ] && [ "$_v" -gt 0 ] && _ver="$_v"
  done
  if [ -n "$_ver" ]; then
    # gfx_target_version = major*10000 + minor*100 + stepping
    # (e.g. 90010 -> gfx90a, 100300 -> gfx1030)
    GFX_ARCH=$(printf 'gfx%d%d%x' $((_ver / 10000)) $((_ver / 100 % 100)) $((_ver % 100)))
  fi
fi
_gfx="${GFX_ARCH:-}"
if [ -z "$_gfx" ]; then
  echo "ERROR: cannot detect the GPU architecture (no access to /dev/kfd or KFD sysfs)." >&2
  echo "       Install hip-runtime-amd on the host, or set GFX_ARCH, or write the" >&2
  echo "       asset family into ./.gfx-arch (gfx908 gfx90a gfx103X gfx110X gfx1150" >&2
  echo "       gfx1151 gfx120X)." >&2
  exit 1
fi
case "$_gfx" in
  gfx103*) _gfx=gfx103X ;;
  gfx110*) _gfx=gfx110X ;;
  gfx120*) _gfx=gfx120X ;;
  gfx908|gfx90a|gfx1150|gfx1151) ;;
  *)
    echo "ERROR: unslothai/llama.cpp publishes no ROCm bundle for $_gfx" >&2
    echo "       known assets: gfx103X gfx110X gfx1150 gfx1151 gfx120X gfx908 gfx90a" >&2
    echo "       set GFX_ARCH to one of them to override detection" >&2
    exit 1 ;;
esac
else
_gfx=''
fi
pkgdesc="Unsloth's llama.cpp fork, upstream prebuilt ROCm bundle for the build host's GPU (self-contained runtime) - llama-server, quantize"
arch=('x86_64')
url='https://github.com/unslothai/llama.cpp'
license=('MIT')
provides=('unsloth-llama.cpp')
conflicts=('unsloth-llama.cpp')
# Both packages install the same tree under /usr/lib/unsloth/llama.cpp, so
# they can never coexist. replaces makes the swap a single prompt: installing
# this one while -git is present asks to replace it (and vice versa).
replaces=('unsloth-llama.cpp-rocm-git')
depends=('glibc' 'libatomic' 'libgcc' 'libstdc++' 'python')
makedepends=('hip-runtime-amd')
options=('!strip' '!debug')
source=(
  "app-$_commit-linux-x64-rocm-${_gfx}.tar.gz::https://github.com/unslothai/llama.cpp/releases/download/$_commit/app-$_commit-linux-x64-rocm-${_gfx}.tar.gz"
  "convert_hf_to_gguf.py::https://raw.githubusercontent.com/unslothai/llama.cpp/$_commit/convert_hf_to_gguf.py"
  "convert_lora_to_gguf.py::https://raw.githubusercontent.com/unslothai/llama.cpp/$_commit/convert_lora_to_gguf.py"
  "LICENSE::https://raw.githubusercontent.com/unslothai/llama.cpp/$_commit/LICENSE"
)
# The bundle URL depends on the builder's GPU, so no checksum can be pinned.
sha256sums=('SKIP' 'SKIP' 'SKIP' 'SKIP')

package() {
  # The bundle extracts flat (tar entries are "./"), so its files sit in
  # $srcdir next to the source symlinks makepkg places there. Copy the tree,
  # then replace the symlinked sources: cp -a would keep them as dangling
  # links to the build-time SRCDEST, so reinstall scripts/LICENSE properly.
  local _dest="$pkgdir/usr/lib/unsloth/llama.cpp"
  local _tar="app-$_commit-linux-x64-rocm-${_gfx}.tar.gz"
  install -dm755 "$_dest"
  cp -a "$srcdir"/. "$_dest"/
  rm -f "$_dest/$_tar" "$_dest/convert_hf_to_gguf.py" \
        "$_dest/convert_lora_to_gguf.py" "$_dest/LICENSE"
  install -m644 "$srcdir/convert_hf_to_gguf.py" "$_dest/convert_hf_to_gguf.py"
  install -m644 "$srcdir/convert_lora_to_gguf.py" "$_dest/convert_lora_to_gguf.py"
  ln -s convert_hf_to_gguf.py "$_dest/convert-hf-to-gguf.py"

  # Unsloth Studio prefers the UNSLOTH_PREBUILT_INFO.json marker's release_tag
  # for the version display (e.g. "b13171-mix-fb9792b"); without a marker it
  # falls back to `llama-server --version`, which reports only "b13171" and
  # drops the -mix-<sha> suffix that identifies the actual build. Write a
  # minimal marker with the full release identity derived from $_commit so the
  # Engine list shows the exact installed build. No ".unsloth-studio-owned"
  # marker and update checks stay disabled (see unsloth-studio.env), so Studio
  # never self-updates over AUR-managed files.
  python - "$_dest" "$_commit" <<'PY'
import json, pathlib, sys
root = pathlib.Path(sys.argv[1])
full = sys.argv[2]                       # e.g. b13171-mix-fb9792b
base = full.split("-mix-", 1)[0]         # e.g. b13171
marker = {
    "requested_tag": "latest",
    "tag": base,
    "release_tag": full,
    "published_repo": "unslothai/llama.cpp",
    "backend": "rocm",
    "backend_request": "auto",
    "source": "aur",
}
(root / "UNSLOTH_PREBUILT_INFO.json").write_text(
    json.dumps(marker, indent=2), encoding="utf-8"
)
PY

  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -dm755 "$pkgdir/usr/share/doc/$pkgname"
  cat > "$pkgdir/usr/share/doc/$pkgname/NOTE" <<'EOF'
This package installs Unsloth's upstream prebuilt llama.cpp ROCm bundle for
the GPU architecture detected at build time (amdgpu-arch). It is fully
self-contained (bundled ROCm libraries, RUNPATH=$ORIGIN) and does not use
the system ROCm runtime. Point Studio at it with:
  UNSLOTH_LLAMA_CPP_PATH=/usr/lib/unsloth/llama.cpp
EOF
}
