pkgname=agentbench-bin
pkgver=0.15.0
pkgrel=1
pkgdesc='Harness that runs coding agents in git worktrees with an issue tracker, desktop app and headless server'
arch=('x86_64' 'aarch64')
url='https://github.com/v0l/agentbench'
license=('GPL-3.0-only')
depends=('alsa-lib' 'gcc-libs' 'glibc' 'hicolor-icon-theme' 'libglvnd' 'libx11' 'libxcb' 'libxcursor' 'libxi' 'libxkbcommon' 'libxkbcommon-x11' 'vulkan-icd-loader' 'wayland')
optdepends=('git: worktrees for agent sessions'
            'github-cli: GitHub issue and pull request sync'
            'ffmpeg: audio and video input'
            'libnotify: desktop notifications'
            'nvidia-utils: GPU readings')
provides=('agentbench' 'agentbench-server')
conflicts=('agentbench' 'agentbench-server')
options=('!debug')
_asset=agentbench-v$pkgver
source_x86_64=("$_asset-x86_64-unknown-linux-gnu.tar.gz::https://github.com/v0l/agentbench/releases/download/v$pkgver/$_asset-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("$_asset-aarch64-unknown-linux-gnu.tar.gz::https://github.com/v0l/agentbench/releases/download/v$pkgver/$_asset-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('706e4f96f282ff1ae547f59e2d006259fa6682c421fd07c242f19daeb452ba76')
sha256sums_aarch64=('702fbfe53969735d8a0135b36dec16f2336bdb5801f83d3b6c55c8949eae7acf')

package() {
    cd "$srcdir/$_asset-$CARCH-unknown-linux-gnu"
    for bin in agentbench agentbench-server; do
        install -Dm755 "$bin" "$pkgdir/usr/bin/$bin"
    done
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 README.md "$pkgdir/usr/share/doc/agentbench/README.md"
    install -Dm644 agentbench.desktop "$pkgdir/usr/share/applications/agentbench.desktop"
    install -Dm644 icon-256.png "$pkgdir/usr/share/icons/hicolor/256x256/apps/agentbench.png"
    install -Dm644 agentbench-worker.service "$pkgdir/usr/lib/systemd/user/agentbench-worker.service"
    sed -i 's|%h/.cargo/bin/agentbench-server|/usr/bin/agentbench-server|' "$pkgdir/usr/lib/systemd/user/agentbench-worker.service"
}
