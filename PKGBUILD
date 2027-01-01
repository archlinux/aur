# Maintainer: Bingusfan360 <bingusfan360@proton.me>
#
# MOSS-AI (moss_brain): MOSS-Frontier-v7.0 neuro-symbolic reasoning engine,
# native R9700 .mhf runtime, AgentEngineV5 workspace/scratchpad sandbox,
# MOSS Mission Control, moss-frontier CLI REPL, and MOSS Studio GUI.

pkgname=moss-ai
pkgver=0.5.0
pkgrel=2
pkgdesc="MOSS-AI — MOSS-Frontier-v7.0 neuro-symbolic AI, moss-frontier REPL, AgentEngineV5 bwrap workspace, Mission Control, and MOSS Studio desktop workbench."
arch=('any')
url="https://gitlab.com/Bingusfan360/moss-ai"
license=('MIT')
depends=('python>=3.11' 'python-pytorch' 'python-numpy' 'python-safetensors' 'python-requests')
optdepends=(
  'python-pyside6: MOSS Studio desktop GUI (moss-desktop)'
  'python-rich: rich terminal UI for moss-frontier REPL'
  'python-sympy: SymPy Program-of-Thought math verification in Frontier v7.0'
  'bubblewrap: OS-level bwrap sandbox for Workspace Scratchpad and Agent tools'
  'python-textual: interactive terminal UI'
  'moss-language: native MOSS Living-Law formal proof verification'
)
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
source=("$url/-/archive/v${pkgver}/moss-ai-v${pkgver}.tar.gz")
sha256sums=('c01389c0dcfe6891412f738a9c249525e82c2bd654aaf1810e70f210a17c5bd5')

build() {
  cd "moss-ai-v${pkgver}"
  python -m build --wheel --no-isolation
}

package() {
  cd "moss-ai-v${pkgver}"
  local pyver
  pyver="$(python -c 'import sys; print(f"{sys.version_info.major}.{sys.version_info.minor}")')"
  local priv_root="$pkgdir/usr/lib/moss-ai"
  local priv_site="$priv_root/site-packages"
  local pub_site="$pkgdir/usr/lib/python${pyver}/site-packages"
  local stage="$srcdir/_install_stage"

  rm -rf "$stage"
  python -m installer --destdir="$stage" dist/*.whl

  # Keep the full wheel under a private prefix so internal `moss` (seth) and
  # `runtime` namespaces never collide with `moss` (MahoragaOS) or
  # `moss-language` in global site-packages.
  install -d "$priv_site" "$pub_site" "$pkgdir/usr/bin" \
    "$priv_root/scripts" "$priv_root/moss" "$priv_site/research/novel_archs"
  cp -a "$stage/usr/lib/python${pyver}/site-packages/." "$priv_site/"

  # Bundle LICHEN-ZERO Gen-5 modules (used by Frontier v7.0) cleanly inside private prefix
  touch "$priv_site/research/__init__.py" "$priv_site/research/novel_archs/__init__.py"
  local rmod
  for rmod in lichen_zero.py lichen_gen5.py esynth_moss_synth.py; do
    if [ -f "research/novel_archs/$rmod" ]; then
      install -Dm644 "research/novel_archs/$rmod" "$priv_site/research/novel_archs/$rmod"
    fi
  done

  # Bundle Frontier CLI, Mission Control dashboard & static assets inside private prefix
  if [ -d "moss/dashboard" ]; then
    cp -a "moss/dashboard" "$priv_root/moss/dashboard"
  fi
  local sc
  for sc in moss_frontier_cli.py moss_mission_control.py eval_moss_living_laws_bench.py; do
    if [ -f "scripts/$sc" ]; then
      install -Dm755 "scripts/$sc" "$priv_root/scripts/$sc"
    fi
  done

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

  # Install standalone wrappers for moss-frontier and moss-mission-control
  cat > "$pkgdir/usr/bin/moss-frontier" <<'EOF'
#!/usr/bin/env bash
set -euo pipefail
export PYTHONPATH="/usr/lib/moss-ai/site-packages:/usr/lib/moss-ai/scripts${PYTHONPATH:+:$PYTHONPATH}"
exec /usr/bin/python3 /usr/lib/moss-ai/scripts/moss_frontier_cli.py "$@"
EOF
  chmod 0755 "$pkgdir/usr/bin/moss-frontier"

  cat > "$pkgdir/usr/bin/moss-mission-control" <<'EOF'
#!/usr/bin/env bash
set -euo pipefail
export PYTHONPATH="/usr/lib/moss-ai/site-packages:/usr/lib/moss-ai/scripts${PYTHONPATH:+:$PYTHONPATH}"
exec /usr/bin/python3 /usr/lib/moss-ai/scripts/moss_mission_control.py "$@"
EOF
  chmod 0755 "$pkgdir/usr/bin/moss-mission-control"

  # Install freedesktop/rofi desktop launchers & scalable SVG icon
  install -d "$pkgdir/usr/share/applications" "$pkgdir/usr/share/icons/hicolor/scalable/apps"
  PYTHONPATH="$priv_site" python - "$pkgdir/usr/share/icons/hicolor/scalable/apps/moss-ai-studio.svg" <<'PY'
import sys
from pathlib import Path
from moss_desktop.theme import MOSS_SVG_ICON
Path(sys.argv[1]).write_text(MOSS_SVG_ICON.rstrip() + "\n", encoding="utf-8")
PY

  cat > "$pkgdir/usr/share/applications/moss-ai-studio.desktop" <<'EOF'
[Desktop Entry]
Version=1.0
Type=Application
Name=MOSS Studio
GenericName=MOSS Frontier v7.0 Neural AI Workbench
Comment=Local Neuro-Symbolic AI, Workspace, bwrap Scratchpad & Living-Law Workbench
Exec=/usr/bin/moss-desktop
Icon=moss-ai-studio
Terminal=false
Categories=Development;Science;ArtificialIntelligence;
Keywords=MOSS;Frontier;v7;AI;Studio;Workspace;Scratchpad;Agent;RSI;Roots;
StartupNotify=true
StartupWMClass=moss-desktop
EOF

  cat > "$pkgdir/usr/share/applications/moss-frontier-chat.desktop" <<'EOF'
[Desktop Entry]
Version=1.0
Type=Application
Name=MOSS Frontier Chat
GenericName=MOSS Frontier v7.0 Terminal REPL
Comment=Interactive MOSS-Frontier-v7.0 neuro-symbolic terminal chat (SymPy, bwrap, Living Laws, LICHEN-ZERO)
Exec=/usr/bin/moss-frontier chat
Icon=moss-ai-studio
Terminal=true
Categories=Development;Science;ConsoleOnly;
Keywords=MOSS;Frontier;v7;Chat;REPL;TUI;AI;SymPy;Proof;
StartupNotify=false
EOF

  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  if [ -f LICENSE ]; then
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  fi
}
