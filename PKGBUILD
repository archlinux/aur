# Maintainer: Ahmet Önder Moğol <aomogol at gmail dot com>
pkgname=ai-sysdoc-git
_pkgname=ai-sysdoc
pkgver=0.1.0.r24.g3e9c205
pkgrel=1
pkgdesc="AI-assisted diagnosis of Linux crashes and failed systemd units (Claude Code, Codex)"
arch=('any')
url="https://github.com/aomogol/ai-sysdoc"
license=('MIT')
depends=('bash' 'systemd' 'libnotify' 'perl' 'util-linux' 'findutils')
makedepends=('git')
checkdepends=('perl')
optdepends=('gdb: backtrace in crash context'
            'debuginfod: symbol information for backtraces'
            'claude-code: Claude Code agent'
            'openai-codex: Codex agent'
            'bubblewrap: read-only filesystem for agents in readonly mode'
            'socat: Claude Code Bash sandbox in readonly mode'
            'opencode: OpenCode agent'
            'ollama: local model agent')
provides=("$_pkgname")
conflicts=("$_pkgname")
install=ai-sysdoc-git.install
source=("$_pkgname::git+$url.git")
sha256sums=('SKIP')

# v0.1.0-3-gabc1234 -> 0.1.0.r3.gabc1234; without tags: r<commit count>.g<hash>
pkgver() {
  cd "$_pkgname"
  git describe --long --tags --abbrev=7 2>/dev/null | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g' ||
    printf 'r%s.g%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

check() {
  cd "$_pkgname"
  tests/redact.sh
}

package() {
  cd "$_pkgname"
  install -Dm755 bin/ai-sysdoc "$pkgdir/usr/bin/ai-sysdoc"
  install -Dm644 -t "$pkgdir/usr/lib/ai-sysdoc" lib/*.sh lib/*.rules
  install -Dm644 -t "$pkgdir/usr/share/doc/$_pkgname/agents" examples/agents/*
  install -Dm644 -t "$pkgdir/usr/lib/systemd/user" systemd/*.service
  sed -i 's#%h/.local/bin#/usr/bin#' "$pkgdir"/usr/lib/systemd/user/ai-sysdoc-{watch,unit@}.service
  install -Dm644 skills/sysdoc-diagnose/SKILL.md "$pkgdir/usr/share/ai-sysdoc/skills/sysdoc-diagnose/SKILL.md"
  install -Dm644 -t "$pkgdir/usr/share/doc/$_pkgname" README.md CHANGELOG.md
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
