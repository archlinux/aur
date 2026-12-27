# Maintainer: Jonatan Jonasson <notes@madeingotland.com> https://aur.archlinux.org/account/Notes

pkgname=openai-codex-reasoning
pkgver=0.180.0
pkgrel=3
pkgdesc="OpenAI Codex CLI with raw reasoning traces enabled by default"
arch=('x86_64' 'aarch64')
url="https://github.com/openai/codex"
license=('Apache-2.0')
depends=(
  'bzip2'
  'libcap'
  'openssl'
  'gcc-libs'
  'glibc'
)
makedepends=(
  'cargo'
  'git'
)
optdepends=(
  'git: built-in PR helpers'
  'ripgrep: accelerated large-repo search'
)
provides=('openai-codex')
conflicts=(
  'openai-codex'
  'openai-codex-bin'
  'openai-codex-reasoning-bin'
)
replaces=('openai-codex-reasoning-bin')
options=('!debug' '!lto')

_source_dir='codex'
source=(
  "${_source_dir}::git+https://github.com/openai/codex.git#tag=rust-v${pkgver}"
  'default-raw-reasoning.patch'
)

prepare() {
  cd "${srcdir}/${_source_dir}"

  if ! grep -q 'unwrap_or(true)' codex-rs/core/src/config/mod.rs; then
    patch -Np1 -i "${srcdir}/default-raw-reasoning.patch"
  fi

  cd codex-rs

  export RUSTUP_TOOLCHAIN=stable

  python3 - "${srcdir}/${_source_dir}/codex-rs/Cargo.toml" "${pkgver}" <<'PY'
from pathlib import Path
import sys

manifest_path = Path(sys.argv[1])
build_version = sys.argv[2]
lines = manifest_path.read_text().splitlines()

in_workspace_package = False
updated = False
for index, line in enumerate(lines):
    stripped = line.strip()
    if stripped == "[workspace.package]":
        in_workspace_package = True
        continue
    if in_workspace_package and stripped.startswith("[") and stripped.endswith("]"):
        break
    if in_workspace_package and stripped.startswith("version = "):
        lines[index] = f'version = "{build_version}"'
        updated = True
        break

if not updated:
    raise SystemExit("failed to update [workspace.package].version in Cargo.toml")

manifest_path.write_text("\n".join(lines) + "\n")
PY

  cargo fetch --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "${srcdir}/${_source_dir}/codex-rs"

  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  export CARGO_PROFILE_RELEASE_DEBUG="${CARGO_PROFILE_RELEASE_DEBUG:-0}"
  export CARGO_PROFILE_RELEASE_LTO="${CARGO_PROFILE_RELEASE_LTO:-thin}"
  export CARGO_PROFILE_RELEASE_CODEGEN_UNITS="${CARGO_PROFILE_RELEASE_CODEGEN_UNITS:-8}"
  export CARGO_BUILD_JOBS="${CARGO_BUILD_JOBS:-2}"
  export CMAKE_BUILD_PARALLEL_LEVEL="${CMAKE_BUILD_PARALLEL_LEVEL:-2}"

  cargo build --release \
    -p codex-cli \
    -p codex-exec \
    -p codex-linux-sandbox
}

package() {
  cd "${srcdir}/${_source_dir}/codex-rs"

  install -Dm755 target/release/codex "${pkgdir}/usr/bin/codex"
  install -Dm755 target/release/codex-exec "${pkgdir}/usr/bin/codex-exec"
  install -Dm755 target/release/codex-linux-sandbox \
    "${pkgdir}/usr/bin/codex-linux-sandbox"
  install -Dm644 "${srcdir}/${_source_dir}/LICENSE" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
sha256sums=('f20e16fa1a28ce528b98808f075533a2f46b3516031e418fe6004bab4d76242c'
            'dd39bdc924e771e1400f3fbb98c8b48767ed135f0c79a9b99b8ee7da95627758')
