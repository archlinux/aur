# Maintainer: Damon Petta <d at disassemble dot net>

pkgname=sanpedro-bin
pkgver=0.1.1
pkgrel=1
pkgdesc='Self-governing libkrun microVM jails for agents, corporate stacks, and isolated work. Pre-compiled.'
arch=('x86_64')
url='https://github.com/daemonp/sanpedro'
license=('MIT')
depends=('gcc-libs' 'glibc' 'libkrun' 'shadow' 'podman')
optdepends=(
    'passt: full L3 guest networking, VPNs, WireGuard, and Cloudflare WARP'
    'waypipe: fallback Wayland forwarding when cross-domain GPU display is unavailable'
    'btrfs-progs: instant CoW rootfs snapshots and zstd recompression'
    'libnotify: guest-to-host desktop notifications and YubiKey FIDO2 touch prompts'
    'openssh: connect to jails via sanpedro <jail> ssh'
    'git: build custom microVM kernel via sanpedro kernel build'
)
provides=('sanpedro')
conflicts=('sanpedro' 'sanpedro-debug')
options=('!debug')

source_x86_64=("${url}/releases/download/v${pkgver}/sanpedro_${pkgver}_x86_64.tar.gz")
sha256sums_x86_64=('6ae639571b9ec6e6e624a43b7dfac867e4814f215c11cfb1c3a2c24b0fd414d8')

package() {
    local bundle="${srcdir}/sanpedro_${pkgver}_${CARCH}"

    # Host CLI and static musl guest PID 1 agent
    install -Dm0755 "${bundle}/sanpedro" "${pkgdir}/usr/bin/sanpedro"
    install -Dm0755 "${bundle}/sanpedro-agent" "${pkgdir}/usr/lib/sanpedro/sanpedro-agent"

    # Guest rootfs & custom kernel build assets
    install -Dm0755 "${bundle}/rootfs/build.sh" "${pkgdir}/usr/share/sanpedro/rootfs/build.sh"
    install -Dm0644 -t "${pkgdir}/usr/share/sanpedro/rootfs/" \
        "${bundle}/rootfs/Containerfile" \
        "${bundle}/rootfs/opencode-default.json" \
        "${bundle}/rootfs/zshrc" \
        "${bundle}/rootfs/starship.toml" \
        "${bundle}/rootfs/chromium-flags.conf" \
        "${bundle}/rootfs/pipewire-virtio-snd.conf"
    install -Dm0755 "${bundle}/kernel/build.sh" "${pkgdir}/usr/share/sanpedro/kernel/build.sh"
    install -Dm0644 "${bundle}/kernel/Containerfile" "${pkgdir}/usr/share/sanpedro/kernel/Containerfile"

    # Dynamic shell completions
    install -Dm0644 "${bundle}/completions/_sanpedro" \
        "${pkgdir}/usr/share/zsh/site-functions/_sanpedro"
    install -Dm0644 "${bundle}/completions/sanpedro.bash" \
        "${pkgdir}/usr/share/bash-completion/completions/sanpedro"
    install -Dm0644 "${bundle}/completions/sanpedro.fish" \
        "${pkgdir}/usr/share/fish/vendor_completions.d/sanpedro.fish"

    install -Dm0644 "${bundle}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm0644 "${bundle}/README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
