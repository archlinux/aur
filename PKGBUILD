# Maintainer: Arash Mousavi <mousavi.arash@gmail.com>

pkgname=cli-agent-orchestrator
pkgver=2.6.0
pkgrel=1
pkgdesc="Multi-agent orchestration for AI coding CLIs (Claude Code, Kiro, Codex, ...) in isolated tmux sessions"
arch=('x86_64' 'aarch64')
url="https://github.com/awslabs/cli-agent-orchestrator"
license=('Apache-2.0')
depends=('python' 'tmux')
makedepends=('git' 'cargo' 'nodejs' 'npm' 'uv')
options=('!strip' '!debug')
source=("git+$url.git#tag=v$pkgver")
sha256sums=('SKIP')

# Self-contained venv: upstream pins (e.g. libtmux<0.67.2) conflict with Arch's python-* packages.
# A major python upgrade (3.14 -> 3.15) needs a pkgrel bump/rebuild.
_venv=/opt/$pkgname

build() {
  cd $pkgname
  (cd web && npm ci && npm run build)
  (cd cao_mcp_apps && npm ci && npm run build:all)
  python scripts/build_tui.py build
  uv build --wheel --no-python-downloads -o dist
  uv export --frozen --no-dev --no-emit-project --no-header -o requirements.txt
}

package() {
  cd $pkgname
  uv venv --no-python-downloads --python /usr/bin/python "$pkgdir$_venv"
  uv pip install --no-python-downloads --python "$pkgdir$_venv/bin/python" \
    --require-hashes -r requirements.txt
  uv pip install --no-python-downloads --python "$pkgdir$_venv/bin/python" --no-deps dist/*.whl

  rm "$pkgdir$_venv"/lib/python*/site-packages/cli_agent_orchestrator-*.dist-info/direct_url.json
  # strip $pkgdir from venv scripts, then byte-compile with the final paths
  sed -i "s|$pkgdir||g" "$pkgdir$_venv"/bin/*
  python -m compileall -q -j0 -s "$pkgdir" -p / "$pkgdir$_venv/lib"

  install -d "$pkgdir/usr/bin"
  for _b in cao cao-server cao-mcp-server cao-ops-mcp-server; do
    ln -s "$_venv/bin/$_b" "$pkgdir/usr/bin/$_b"
  done
  install -Dm644 LICENSE NOTICE -t "$pkgdir/usr/share/licenses/$pkgname"
}
