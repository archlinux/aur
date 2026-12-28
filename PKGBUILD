# Maintainer: Damon Petta <d at disassemble dot net>

pkgname=sanpedro
pkgver=0.2.0
pkgrel=1
pkgdesc='Self-governing libkrun microVM jails for agents, corporate stacks, and isolated work'
arch=('x86_64')
url='https://github.com/daemonp/sanpedro'
license=('MIT')
depends=('gcc-libs' 'glibc' 'libkrun' 'shadow' 'podman')
makedepends=('cargo' 'rust-musl')
optdepends=(
    'passt: full L3 guest networking, VPNs, WireGuard, and Cloudflare WARP'
    'waypipe: fallback Wayland forwarding when cross-domain GPU display is unavailable'
    'btrfs-progs: instant CoW rootfs snapshots and zstd recompression'
    'libnotify: guest-to-host desktop notifications and YubiKey FIDO2 touch prompts'
    'openssh: connect to jails via sanpedro <jail> ssh'
    'git: build custom microVM kernel via sanpedro kernel build'
)
options=('!lto' '!debug')
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
b2sums=('cb73b4cc3838b4d672bf789402b0c04ab040182126c5a9fe90029891f3057b8a01adf16ea1708bd3716c9039f4d9b17f97f9a6eb6745b049594d7cee9fba4f48')

prepare() {
    cd "$pkgname-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target x86_64-unknown-linux-gnu --target x86_64-unknown-linux-musl
}

build() {
    cd "$pkgname-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo build --frozen --release -p sanpedro
    cargo build --frozen --release --target x86_64-unknown-linux-musl -p sanpedro-agent
}

check() {
    cd "$pkgname-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo test --frozen --workspace
}

package() {
    cd "$pkgname-$pkgver"

    # Host CLI and static musl guest PID 1 agent
    install -Dm0755 "target/release/$pkgname" "$pkgdir/usr/bin/$pkgname"
    install -Dm0755 "target/x86_64-unknown-linux-musl/release/sanpedro-agent" \
        "$pkgdir/usr/lib/$pkgname/sanpedro-agent"

    # Guest rootfs & custom kernel build assets
    install -Dm0755 "rootfs/build.sh" "$pkgdir/usr/share/$pkgname/rootfs/build.sh"
    install -Dm0644 -t "$pkgdir/usr/share/$pkgname/rootfs/" \
        rootfs/Containerfile \
        rootfs/opencode-default.json \
        rootfs/zshrc \
        rootfs/starship.toml \
        rootfs/chromium-flags.conf \
        rootfs/pipewire-virtio-snd.conf \
        rootfs/sommelier-cursor-scaling.patch
    install -Dm0755 "kernel/build.sh" "$pkgdir/usr/share/$pkgname/kernel/build.sh"
    install -Dm0644 "kernel/Containerfile" "$pkgdir/usr/share/$pkgname/kernel/Containerfile"

    # Dynamic shell completions
    install -d \
        "$pkgdir/usr/share/zsh/site-functions" \
        "$pkgdir/usr/share/bash-completion/completions" \
        "$pkgdir/usr/share/fish/vendor_completions.d"
    "target/release/$pkgname" completions zsh \
        | sed 's/^compdef _sanpedro sanpedro$/_sanpedro "$@"/' \
        > "$pkgdir/usr/share/zsh/site-functions/_sanpedro"
    "target/release/$pkgname" completions bash \
        > "$pkgdir/usr/share/bash-completion/completions/sanpedro"
    "target/release/$pkgname" completions fish \
        > "$pkgdir/usr/share/fish/vendor_completions.d/sanpedro.fish"
    chmod 0644 \
        "$pkgdir/usr/share/zsh/site-functions/_sanpedro" \
        "$pkgdir/usr/share/bash-completion/completions/sanpedro" \
        "$pkgdir/usr/share/fish/vendor_completions.d/sanpedro.fish"

    install -Dm0644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm0644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
