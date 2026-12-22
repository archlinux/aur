pkgname=agentbench-bin
pkgver=0.16.0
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
sha256sums_x86_64=('956e53dcd1582af8b9db75a7b45a68a07a24d518b6217ab3d39d1176a9b03e19')
sha256sums_aarch64=('2f6a5fdb7f3781a71fec4daaf44c7f649680d9bb7b00703c981782056deb8b2f')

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
