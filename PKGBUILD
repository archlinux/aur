_fwver=580.178.04 # Check README.md for compatible version
_commit=9d0dd32c1a08968b77a6ede0cebad6ed4d700868

pkgbase=nvdriver
pkgname=(nvdriver-dkms nvdriver-utils)
pkgver=0.5.0
pkgrel=1
pkgdesc="A clean-room, open-source #![no_std] Rust Linux kernel driver for NVIDIA GPUs."
arch=(x86_64 aarch64)
url=https://github.com/nvdriver/nvdriver
license=(MIT)
depends=(python)
makedepends=(rustup git)
options=('!strip')
source=("git+https://github.com/nvdriver/nvdriver.git#commit=${_commit}"
        "https://download.nvidia.com/XFree86/Linux-x86_64/${_fwver}/NVIDIA-Linux-x86_64-${_fwver}.run"
        0001-add-uvm-and-modeset-bridge.diff
        0002-no-check-or-build-rust.diff)
sha256sums=('cf2982124c326ca5913b89b3a673c0acf1c7e73e917a2c9e4e75ebc5faa7ea06'
            '5975a86ee45bffcb626f51ae33d1169b108186a2ea47ad651e72f13fa4b6d6f9'
            '635bb641b16f28f0d6808a25db6215c81ff76548e92c2ff8c686276451156970'
            '68d79435757a4c3c798ec687b27d95b90b9e83537e72b519d17b170959854e55')


prepare() {
    sh NVIDIA-Linux-x86_64-${_fwver}.run --extract-only
    cd "${pkgbase}"
    patch -Np1 -i ../0001-add-uvm-and-modeset-bridge.diff
    patch -Np1 -i ../0002-no-check-or-build-rust.diff
    export RUSTUP_TOOLCHAIN=stable
    export RUSTUP_HOME="${srcdir}/rustup"
    rustup toolchain install
    rustup target add "${CARCH}-unknown-none"
    cargo fetch --locked --target "${CARCH}-unknown-none"
    cd src/tools/nvdriver-tune
    cargo fetch --locked --target host-tuple
}
pkgver() {
    cd "${pkgbase}"
    git describe --tags --long | sed 's/v//;s/-/.r/;s/-/./g;s/.r0.*//'
}
build() {
    cd "${pkgbase}"
    python ./tools/extract_gv100_firmware.py \
        --rm-object="${srcdir}/NVIDIA-Linux-${CARCH}-${_fwver}/kernel/nvidia/nv-kernel.o_binary" \
        --family=all \
        --out="${srcdir}/firmware/lib/firmware/nvidia-rs/${_fwver}/gv100.fw"    
    export RUSTUP_TOOLCHAIN=stable
    export RUSTUP_HOME="${srcdir}/rustup"
    export CARGO_TARGET_DIR=target
    make -C src/nvidia all
    cargo build --frozen --release --all-features --manifest-path src/tools/nvdriver-tune/Cargo.toml
}
package_nvdriver-dkms() {
    pkgdesc+=" - DKMS source"
    depends+=(dkms)
    optdepends+=('nvdriver-utils: Firmware and compatibility layer.')
    cd "${pkgbase}"
    mkdir -p "${pkgdir}/usr/src/${pkgbase}-${pkgver%.r*}"
    cp -a -t "${pkgdir}/usr/src/${pkgbase}-${pkgver%.r*}" \
        kernel-open
    install -Dm644 -t "${pkgdir}/usr/src/${pkgbase}-${pkgver%.r*}" \
        Makefile \
        utils.mk \
        version.mk \
        dkms.conf
    install -Dm644 -t "${pkgdir}/usr/src/${pkgbase}-${pkgver%.r*}/src/nvidia" \
        src/nvidia/Makefile
    install -Dm755 -t "${pkgdir}/usr/src/${pkgbase}-${pkgver%.r*}/tools" \
        tools/timer-timeout-build-product.py
    find "${pkgdir}/usr/src/${pkgbase}-${pkgver%.r*}/tools" -type f -name "*.py" \
        -exec sed -i 's/env //' '{}' +
    install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
package_nvdriver-utils() {
    pkgdesc+=" - Utilities"
    depends+=(glibc libgcc sh)
    optdepends+=('volta-forever: CUDA 13 compatibility for Volta / V100' # github.com/nbald/volta-forever
                 'python-yaml: Integration with nvidia-container-toolkit')
    cp -a "${srcdir}/firmware" "${pkgdir}/usr"
    install -Dm644 -t "${pkgdir}/usr/lib/firmware/nvidia-rs/${_fwver}" \
        "${srcdir}/NVIDIA-Linux-${CARCH}-${_fwver}/firmware/"*.bin
    cd "${pkgbase}"
    # install.sh
    install -Dm644 /dev/stdin "${pkgdir}/usr/lib/udev/rules.d/70-${pkgbase}.rules" << EOF
# Note: /dev/nvidia* symlinks are intentionally omitted because nvidia-ctk cdi generate skips
# symlinks (#158); nvdriver-devnodes.service creates real bind mounts at boot.
# /dev/char/195:* symlinks are published so NVML char-major-195 lookups succeed (#178).
KERNEL=="nvidia-rs-rmapi-ctl", MODE="0666", SYMLINK+="char/195:255"
KERNEL=="nvidia-rs-uvm", MODE="0666", SYMLINK+="char/504:0"
KERNEL=="nvidia-rs-modeset", MODE="0666", SYMLINK+="char/195:254"
KERNEL=="nvidia-rs-rmapi-gpu[0-9]*", MODE="0666", SYMLINK+="char/195:%n"

# Standalone DRM KMS/render nodes exposed by nvidia_rs_drm
SUBSYSTEM=="drm", KERNEL=="card[0-9]*", DRIVERS=="nvidia_rs", MODE="0660"
SUBSYSTEM=="drm", KERNEL=="renderD[0-9]*", DRIVERS=="nvidia_rs", MODE="0666"
SUBSYSTEM=="drm", KERNEL=="card[0-9]*|renderD[0-9]*", DRIVERS=="nvidia_rs", TEST!="/etc/udev/rules.d/62-nvdriver-dev.rules", TEST!="/run/udev/rules.d/62-nvdriver-dev.rules", TAG+="uaccess"
EOF
    install -Dm644 /dev/stdin "${pkgdir}/usr/lib/modprobe.d/${pkgbase}.conf" << EOF
blacklist nouveau
blacklist nova_core
blacklist nova_drm
blacklist nvidia
blacklist nvidia_drm
blacklist nvidia_modeset
blacklist nvidia_uvm

install nvidia /bin/false
install nvidia_drm /bin/false
install nvidia_modeset /bin/false
install nvidia_uvm /bin/false

alias char-major-195-* nvidia_rs

options nvidia_rs pci_target=* runtime_engines=1
options nvidia_rs_drm modeset=1
EOF
    install -Dm644 /dev/stdin "${pkgdir}/usr/lib/modules-load.d/nvdriver.conf" << EOF
nvidia_rs
nvidia_rs_modeset
nvidia_rs_drm
EOF
    install -Dm755 tools/bind_dev_nodes.sh "${pkgdir}/usr/bin/nvdriver-bind-dev-nodes"
    install -Dm644 /dev/stdin "${pkgdir}/usr/lib/systemd/system/nvdriver-devnodes.service" << EOF
[Unit]
Description=Bind-mount nvidia_rs character devices onto /dev/nvidia*
After=systemd-modules-load.service systemd-udev-trigger.service modprobe@nvidia_rs.service dev-nvidia\x2drs\x2drmapi\x2dctl.service
Before=docker.service containerd.service nvidia-cdi-refresh.service nvidia-persistenced.service

[Service]
Type=oneshot
RemainAfterExit=yes
ExecStart=/usr/bin/nvdriver-bind-dev-nodes --bind
ExecStop=/usr/bin/nvdriver-bind-dev-nodes --unbind

[Install]
WantedBy=multi-user.target
EOF
    install -Dm755 tools/patch_cdi.py "${pkgdir}/usr/bin/nvdriver-cdi-patch"
    install -Dm644 /dev/stdin "${pkgdir}/usr/lib/systemd/system/nvdriver-tune.service" << EOF
[Unit]
Description=Per-GPU silicon calibrator, profile applier, and fault ratchet for nvidia_rs
ConditionPathIsDirectory=/sys/module/nvidia_rs/parameters
After=systemd-modules-load.service systemd-udev-trigger.service nvdriver-devnodes.service

[Service]
Type=simple
Nice=19
IOSchedulingClass=idle
EnvironmentFile=-/etc/default/nvdriver-tune
ExecStart=/usr/bin/nvdriver-tune watch
Restart=on-failure
RestartSec=5

[Install]
WantedBy=multi-user.target
EOF
    install -Dm755 -t "${pkgdir}/usr/bin" target/release/nvdriver-tune
    install -Dm644 /dev/stdin "${pkgdir}/usr/lib/systemd/system/nvidia-cdi-refresh.service.d/10-nvdriver-dev-char.conf" << EOF
[Unit]
After=nvdriver-devnodes.service

[Service]
ExecStartPost=-/usr/bin/nvdriver-cdi-patch /var/run/cdi/nvidia.yaml
EOF
    install -Dm755 tools/rmapi_namespace_launcher.py "${pkgdir}/usr/bin/nvdriver-rmapi-namespace-launcher"
    sed -i 's/env //' "${pkgdir}/usr/bin/"*
    install -Dm644 -t "${pkgdir}/usr/share/licenses/${pkgname}" licenses/*.txt
}
