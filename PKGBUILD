# SPDX-License-Identifier: Apache-2.0
# Maintainer: Kaz Walker <me@kazatron.com>
pkgname=nexus-virt
pkgver=0.176.0
pkgrel=1
pkgdesc='VM lifecycle daemon for containerd and Kata Containers, and a cluster job scheduler'
arch=('x86_64' 'aarch64')
url='https://github.com/Work-Fort/Nexus'
license=('Apache-2.0')
depends=()
optdepends=(
  'containerd: required when vm-enabled is true'
  'cni-plugins-bin: required for VM networking when vm-enabled is true'
  'coredns: required for VM DNS when vm-enabled is true'
  'kata-all-bin: required for Kata microVMs when vm-enabled is true'
)
makedepends=('go' 'nodejs' 'pnpm')
install=nexus-virt.install
backup=('etc/polkit-1/rules.d/49-nexus-resolved.rules')

_node_exporter_ver=1.10.2
_anvil_kernel_ver=6.19.6

source=("${url}/archive/refs/tags/v${pkgver}.tar.gz")
source_x86_64=("https://github.com/prometheus/node_exporter/releases/download/v${_node_exporter_ver}/node_exporter-${_node_exporter_ver}.linux-amd64.tar.gz"
             "https://github.com/Work-Fort/Anvil/releases/download/v${_anvil_kernel_ver}/vmlinux-${_anvil_kernel_ver}-x86_64.xz")
source_aarch64=("https://github.com/prometheus/node_exporter/releases/download/v${_node_exporter_ver}/node_exporter-${_node_exporter_ver}.linux-arm64.tar.gz"
              "https://github.com/Work-Fort/Anvil/releases/download/v${_anvil_kernel_ver}/Image-${_anvil_kernel_ver}-aarch64.xz")
noextract=("vmlinux-${_anvil_kernel_ver}-x86_64.xz"
           "Image-${_anvil_kernel_ver}-aarch64.xz")
sha256sums=('7dab13d1cd3c1c7b817799b22fd8550386f6c33f71e22cce3247ed060394c834')
sha256sums_x86_64=('c46e5b6f53948477ff3a19d97c58307394a29fe64a01905646f026ddc32cb65b'
                   '6f12bb335921fdc1334c288e52ad7cbf60c10ceabc6a0d0c8ad10f55d66eadef')
sha256sums_aarch64=('de69ec8341c8068b7c8e4cfe3eb85065d24d984a3b33007f575d307d13eb89a6'
                    '57b59b4a290bd8cf5ba3cb768989c851ed1e5dcbabdc155c02cdb1c1ca6155d2')

prepare() {
    if [[ "$CARCH" == "x86_64" ]]; then
        xz -dk --force "${srcdir}/vmlinux-${_anvil_kernel_ver}-x86_64.xz"
    else
        xz -dk --force "${srcdir}/Image-${_anvil_kernel_ver}-aarch64.xz"
    fi
}

build() {
    cd "Nexus-${pkgver}"
    rm -f mise.toml .mise.toml
    export CGO_ENABLED=0
    _ver="${pkgver}-aur"
    # the scheduler's web page, embedded in nexus by -tags ui
    (cd scheduler/web && pnpm install --frozen-lockfile --store-dir "${srcdir}/pnpm-store" && pnpm run build)
    go build -tags ui -trimpath -ldflags "-s -w -X github.com/Work-Fort/Nexus/cmd.Version=${_ver}" -o nexus
    go build -trimpath -ldflags "-s -w" -o nexus-netns ./cmd/nexus-netns/
    go build -trimpath -ldflags "-s -w" -o nexus-cni-exec ./cmd/nexus-cni-exec/
    go build -trimpath -ldflags "-s -w" -o nexus-quota ./cmd/nexus-quota/
    go build -trimpath -ldflags "-s -w" -o nexus-secrets ./cmd/nexus-secrets/
    go build -trimpath -ldflags "-s -w" -o nexus-btrfs ./cmd/nexus-btrfs/
    go build -trimpath -ldflags "-s -w" -o nexus-dns ./cmd/nexus-dns/
    go build -trimpath -ldflags "-s -w" -o nexus-vmm-kill ./cmd/nexus-vmm-kill/
    go build -trimpath -ldflags "-s -w" -o nexus-nft ./cmd/nexus-nft/
    go build -trimpath -ldflags "-s -w" -o nexus-vm-logger ./cmd/nexus-vm-logger/
    go build -trimpath -ldflags "-s -w" -o nexus-isolated-gate ./cmd/nexus-isolated-gate/
    go build -trimpath -ldflags "-s -w" -o nexus-isolated-netns ./cmd/nexus-isolated-netns/
    go build -trimpath -ldflags "-s -w" -o nexus-isolated-verify ./cmd/nexus-isolated-verify/
    go build -trimpath -ldflags "-s -w" -o containerd-shim-kata-isolated-v2 ./cmd/containerd-shim-kata-isolated-v2/
}

package() {
    cd "Nexus-${pkgver}"
    install -Dm755 nexus "${pkgdir}/usr/bin/nexus"
    install -Dm750 nexus-netns "${pkgdir}/usr/bin/nexus-netns"
    install -Dm750 nexus-cni-exec "${pkgdir}/usr/bin/nexus-cni-exec"
    install -Dm750 nexus-quota "${pkgdir}/usr/bin/nexus-quota"
    install -Dm750 nexus-secrets "${pkgdir}/usr/bin/nexus-secrets"
    install -Dm750 nexus-btrfs "${pkgdir}/usr/bin/nexus-btrfs"
    install -Dm750 nexus-dns "${pkgdir}/usr/bin/nexus-dns"
    install -Dm750 nexus-vmm-kill "${pkgdir}/usr/bin/nexus-vmm-kill"
    install -Dm750 nexus-nft "${pkgdir}/usr/bin/nexus-nft"
    install -Dm750 nexus-isolated-netns "${pkgdir}/usr/bin/nexus-isolated-netns"
    install -Dm750 nexus-isolated-verify "${pkgdir}/usr/bin/nexus-isolated-verify"
    # run by the Kata shim, so it needs neither capabilities nor the nexus group
    install -Dm755 nexus-vm-logger "${pkgdir}/usr/bin/nexus-vm-logger"
    # the gate runs inside isolated guests; containerd finds the shim by its name on PATH
    install -Dm755 nexus-isolated-gate "${pkgdir}/usr/bin/nexus-isolated-gate"
    install -Dm755 containerd-shim-kata-isolated-v2 "${pkgdir}/usr/bin/containerd-shim-kata-isolated-v2"
    install -Dm644 dist/nexus.service "${pkgdir}/usr/lib/systemd/user/nexus.service"
    sed -i 's|^ExecStart=%h/.local/bin/nexus |ExecStart=/usr/bin/nexus |' "${pkgdir}/usr/lib/systemd/user/nexus.service"
    grep -q '^ExecStart=/usr/bin/nexus daemon$' "${pkgdir}/usr/lib/systemd/user/nexus.service"
    # group "nexus" may run the setcap helpers (see nexus-virt.install)
    install -Dm644 dist/nexus.sysusers "${pkgdir}/usr/lib/sysusers.d/nexus-virt.conf"
    install -Dm644 dist/nexus.tmpfiles "${pkgdir}/usr/lib/tmpfiles.d/nexus-virt.conf"
    # same as the polkit package: gid 102 is polkitd, which must read the rules
    install -dm750 -g 102 "${pkgdir}/etc/polkit-1/rules.d"
    install -m644 dist/49-nexus-resolved.rules "${pkgdir}/etc/polkit-1/rules.d/49-nexus-resolved.rules"

    # node_exporter from upstream Prometheus release (strip debug symbols to
    # avoid debugedit warnings from makepkg).
    install -Dm755 "${srcdir}/node_exporter-${_node_exporter_ver}.linux-"*/node_exporter "${pkgdir}/usr/bin/node_exporter"
    strip "${pkgdir}/usr/bin/node_exporter"

    # Anvil guest kernel for Kata Containers.
    if [[ "$CARCH" == "x86_64" ]]; then
        install -Dm644 "${srcdir}/vmlinux-${_anvil_kernel_ver}-x86_64" "${pkgdir}/usr/share/nexus/vmlinux"
    else
        install -Dm644 "${srcdir}/Image-${_anvil_kernel_ver}-aarch64" "${pkgdir}/usr/share/nexus/vmlinux"
    fi
}
