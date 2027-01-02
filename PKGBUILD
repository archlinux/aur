# Maintainer: Ahmet Önder Moğol <aomogol at gmail dot com>
pkgname=ai-sysdoc
pkgver=0.2.0
pkgrel=1
pkgdesc="AI-assisted diagnosis of Linux crashes and failed systemd units (Claude Code, Codex)"
arch=('any')
url="https://github.com/aomogol/ai-sysdoc"
license=('MIT')
depends=('bash' 'systemd' 'libnotify' 'perl' 'util-linux' 'findutils')
checkdepends=('perl')
optdepends=('gdb: backtrace in crash context'
            'debuginfod: symbol information for backtraces'
            'claude-code: Claude Code agent'
            'openai-codex: Codex agent'
            'bubblewrap: read-only filesystem for agents in readonly mode'
            'socat: Claude Code Bash sandbox in readonly mode'
            'opencode: OpenCode agent'
            'ollama: local model agent')
conflicts=('ai-sysdoc-git')
install=ai-sysdoc.install
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('3d8973684bb021df00467975ba548ab41d4247ed470924d40ab8c80925f2b93c')

check() {
  cd "$pkgname-$pkgver"
  tests/redact.sh
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 bin/ai-sysdoc "$pkgdir/usr/bin/ai-sysdoc"
  install -Dm644 -t "$pkgdir/usr/lib/ai-sysdoc" lib/*.sh lib/*.rules
  install -Dm644 -t "$pkgdir/usr/share/doc/$pkgname/agents" examples/agents/*
  install -Dm644 -t "$pkgdir/usr/lib/systemd/user" systemd/*.service
  sed -i 's#%h/.local/bin#/usr/bin#' "$pkgdir"/usr/lib/systemd/user/ai-sysdoc-{watch,unit@}.service
  install -Dm644 skills/sysdoc-diagnose/SKILL.md "$pkgdir/usr/share/ai-sysdoc/skills/sysdoc-diagnose/SKILL.md"
  install -Dm644 -t "$pkgdir/usr/share/doc/$pkgname" README.md CHANGELOG.md
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
