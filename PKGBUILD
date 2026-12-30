# Maintainer: jinzhongjia <mail@nvimer.org>

pkgname=noop-jin
pkgver=1.4.11
pkgrel=1
pkgdesc="Your own AI team: daemon and CLI running a fleet of coding agents (jinzhongjia's fork), with primary and worker services"
arch=('x86_64' 'aarch64')
url="https://github.com/jinzhongjia/noop"
license=('MIT')
depends=(
    'bash'
    'coreutils'
    'git'
    'glibc'
    'icu'  # Arch's bun, embedded in the binary, links to it: rebuild when its soname changes
    'systemd'
    'util-linux'
)
makedepends=('bun')
optdepends=(
    'claude-code: run agents with Claude Code'
    'openai-codex: run agents with Codex'
    'opencode: run agents with OpenCode'
    'antigravity-cli: run agents with Antigravity'
    'github-cli: let agents work on GitHub'
)
# the huacnlee/noop package also installs /usr/bin/noop
conflicts=('noop')
install=$pkgname.install
# bun appends the program to its runtime: stripping the binary would remove it
options=('!strip' '!debug')
source=(
    "$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
    'noop-service'
    'noop-primary.service'
    'noop-worker.service'
)
sha256sums=('a18bde8ea7e75aada67cb1ac69f076160a1d273c3e2e41174ee49e939a7d309a'
            '92bf93ef6ad3dde7efb05c9d975aabf6c64b655d7326a83bedf88827a816e7c3'
            'a48cc4bb2aa9b81b86a26ffa738d2c022d6e74765ae767ca0d4a3451b66fb0b4'
            '2e8d02bcd5fa51a4c846b893393b858fc997c655a60d91f72f0fe2e3a0e6fac8')

build() {
    # GitHub records the tag's commit in the archive
    local rev built_at
    rev=$(gzip -cd "$pkgname-$pkgver.tar.gz" | git get-tar-commit-id)
    built_at=$(date -u -d "@${SOURCE_DATE_EPOCH:-$(date +%s)}" +%Y-%m-%dT%H:%M:%SZ)

    cd "noop-$pkgver"
    # since 1.4.9 the daemon bundles npm dependencies (genui), installed from the lockfile
    bun install --frozen-lockfile
    # same as upstream's build:daemon task, for this machine only
    bun build --compile --minify --sourcemap \
        --define "NOOP_VERSION=\"v$pkgver\"" \
        --define "NOOP_REV=\"$rev\"" \
        --define "NOOP_BUILT_AT=\"$built_at\"" \
        src/cli.ts --outfile dist/noop
}

check() {
    cd "noop-$pkgver"
    HOME="$srcdir" dist/noop --version | grep -F "noop v$pkgver ("
}

package() {
    install -Dm755 noop-service "$pkgdir/usr/lib/$pkgname/noop-service"
    install -Dm644 -t "$pkgdir/usr/lib/systemd/user" noop-primary.service noop-worker.service

    cd "noop-$pkgver"
    install -Dm755 dist/noop "$pkgdir/usr/bin/noop"
    install -Dm644 -t "$pkgdir/usr/share/doc/$pkgname" README.md docs/*.md
    install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE
}
