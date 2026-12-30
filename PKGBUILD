# Maintainer: Bingusfan360 <bingusfan360@proton.me>
#
# MOSS-AI (moss_brain): ground-up brain-inspired neural architecture with
# predictive coding, complementary learning systems, metacognition, and
# zero-bf16 compact execution.

pkgname=moss-ai
pkgver=0.4.1
pkgrel=2
pkgdesc="MOSS-AI (moss_brain) — ground-up, brain-inspired neural architecture with predictive coding, complementary learning systems, metacognition, and zero-bf16 compact execution."
arch=('any')
url="https://gitlab.com/Bingusfan360/moss-ai"
license=('MIT')
depends=('python>=3.11' 'python-pytorch' 'python-numpy' 'python-safetensors' 'python-requests')
optdepends=(
  'python-pyside6: MOSS desktop GUI (moss-desktop)'
  'python-rich: TUI output formatting'
  'python-textual: interactive TUI'
  'moss-language: native MOSS DSL strategy evaluation'
)
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
source=("$url/-/archive/v${pkgver}/moss-ai-v${pkgver}.tar.gz")
sha256sums=('94fdafa25d88d481ed8c27a1fa140e399a8adb41931929e3d2e113d0122b623f')

build() {
  cd "moss-ai-v${pkgver}"
  python -m build --wheel --no-isolation
}

package() {
  cd "moss-ai-v${pkgver}"
  local pyver
  pyver="$(python -c 'import sys; print(f"{sys.version_info.major}.{sys.version_info.minor}")')"
  local priv_site="$pkgdir/usr/lib/moss-ai/site-packages"
  local pub_site="$pkgdir/usr/lib/python${pyver}/site-packages"
  local stage="$srcdir/_install_stage"

  rm -rf "$stage"
  python -m installer --destdir="$stage" dist/*.whl

  # Keep the full wheel under a private prefix so internal `moss` (seth) and
  # `runtime` namespaces never collide with `moss` (MahoragaOS) or
  # `moss-language` in global site-packages.
  install -d "$priv_site" "$pub_site" "$pkgdir/usr/bin"
  cp -a "$stage/usr/lib/python${pyver}/site-packages/." "$priv_site/"

  local entry base
  for entry in moss_brain moss_desktop moss_v4 moss_v5 harness; do
    if [ -e "$priv_site/$entry" ]; then
      ln -s "/usr/lib/moss-ai/site-packages/$entry" "$pub_site/$entry"
    fi
  done
  for entry in "$priv_site"/moss_brain-*.dist-info; do
    if [ -e "$entry" ]; then
      base="$(basename "$entry")"
      ln -s "/usr/lib/moss-ai/site-packages/$base" "$pub_site/$base"
    fi
  done

  local bin
  for bin in moss-desktop moss-v5-server seth; do
    python - "$stage/usr/bin/$bin" "$pkgdir/usr/bin/$bin" <<'PY'
import os
import sys

src, dst = sys.argv[1], sys.argv[2]
with open(src, "r", encoding="utf-8") as fh:
    lines = fh.read().splitlines(True)
inject = 'import sys; sys.path.insert(0, "/usr/lib/moss-ai/site-packages")\n'
idx = 0
if idx < len(lines) and lines[idx].startswith("#!"):
    idx += 1
if idx < len(lines) and "coding" in lines[idx] and lines[idx].lstrip().startswith("#"):
    idx += 1
lines.insert(idx, inject)
with open(dst, "w", encoding="utf-8") as fh:
    fh.writelines(lines)
os.chmod(dst, 0o755)
PY
  done

  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  if [ -f LICENSE ]; then
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  fi
}
