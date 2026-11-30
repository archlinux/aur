# Maintainer: Glucy2 <glucy-2@outlook.com>

pkgname=lapower
pkgver="0.3.2"
pkgrel="1"
pkgdesc="Desktop companion for WITRN USB power meters and POWER-Z KM003C/KM002C"
arch=('x86_64')
url="https://github.com/KHWLGH/laPower"
license=('GPL-3.0-only')
depends=('glibc' 'gcc-libs' 'cairo' 'dbus' 'gdk-pixbuf2' 'glib2' 'gtk3' 'libsoup3'
         'systemd-libs' 'webkit2gtk-4.1' 'hicolor-icon-theme')
makedepends=('cargo' 'nodejs' 'npm' 'pkgconf' 'nasm')
optdepends=('noto-fonts-cjk: CJK text in the video report export'
            'ttf-dejavu: Latin text in the video report export')
# upstream's node tests (scripts/clean.mjs, release tooling) run git; the video report tests
# need a system font (the report looks for Noto Sans CJK SC, Source Han Sans SC, WenQuanYi Micro
# Hei or DejaVu Sans)
checkdepends=('git' 'ttf-dejavu')
# aws-lc-sys and openh264-sys2 compile C/C++ into static libraries; with makepkg's default LTO
# flags those hold GCC LTO bytecode, which the lld that rustc links with cannot read.
options=('!lto')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('2f2a21c4241bd5e8fde843a729e60f967952301ae2dd0b7c3e1aea171e1d362d')

prepare() {
    export RUSTUP_TOOLCHAIN=stable
    export npm_config_cache="${srcdir}/npm-cache"
    cd "${srcdir}/laPower-${pkgver}"
    # Only esbuild is needed to generate the frontend; skip every install script.
    # package-lock.json resolves most packages to registry.npmmirror.com, which npm >= 12 refuses
    # as a "remote" source; fetch them from the configured registry instead (integrity is still
    # checked against the lockfile).
    npm ci --ignore-scripts --no-audit --no-fund --replace-registry-host=always
    cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
    export RUSTUP_TOOLCHAIN=stable
    # Keep the target dir in $srcdir whatever the user's cargo config says (build.target-dir).
    export CARGO_TARGET_DIR="${srcdir}/target"
    cd "${srcdir}/laPower-${pkgver}"
    # The same two steps as `tauri build --no-bundle`: the minified frontend is embedded into the
    # binary by tauri-build, and `custom-protocol` makes the release binary serve it.
    node scripts/build-dist.mjs --minify
    cargo build --frozen --release -p lapower --features tauri/custom-protocol
}

check() {
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR="${srcdir}/target"
    cd "${srcdir}/laPower-${pkgver}"
    npm test
    # boot_timing's a_stage_stamp_reaches_the_report_in_process_time asserts debug_build, so it
    # cannot pass in a release profile. Its tests also share one process-wide WEB timing, which
    # the others overwrite, so they race when run in parallel (context_ms_bridges_the_two_clocks
    # fails intermittently); run them on one thread.
    cargo test --frozen --release --workspace -- --test-threads=1 --skip a_stage_stamp_reaches_the_report_in_process_time
}

package() {
    cd "${srcdir}/laPower-${pkgver}"
    install -Dm0755 "${srcdir}/target/release/lapower" "${pkgdir}/usr/bin/lapower"

    for size in 32 128 256 512; do
        install -Dm0644 "src-tauri/icons/${size}x${size}.png" \
            "${pkgdir}/usr/share/icons/hicolor/${size}x${size}/apps/lapower.png"
    done
    install -Dm0644 /dev/stdin "${pkgdir}/usr/share/applications/lapower.desktop" <<'EOF'
[Desktop Entry]
Type=Application
Name=laPower
Comment=Desktop companion for WITRN USB power meters and POWER-Z KM003C/KM002C
Exec=lapower
Icon=lapower
Terminal=false
Categories=Utility;
StartupWMClass=lapower
EOF

    # Upstream asks for these rules ("udev rules (required)" in docs/en/DEVELOPMENT.md) but its
    # Linux packages do not install them. uaccess grants the active local session access.
    install -Dm0644 /dev/stdin "${pkgdir}/usr/lib/udev/rules.d/70-lapower.rules" <<'EOF'
SUBSYSTEM=="hidraw", ATTRS{idVendor}=="0716", TAG+="uaccess"
SUBSYSTEM=="usb", ATTR{idVendor}=="5fc9", ATTR{idProduct}=="0063", TAG+="uaccess"
SUBSYSTEM=="usb", ATTR{idVendor}=="5fc9", ATTR{idProduct}=="0061", TAG+="uaccess"
SUBSYSTEM=="tty", ATTRS{idVendor}=="5fc9", TAG+="uaccess"
EOF

    install -Dm0644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
    # GPL-3.0 and LGPL-3.0 are in /usr/share/licenses/common; COPYRIGHT says which part is under which.
    # Third-party notices are shown in the app's About page (embedded in the binary).
    install -Dm0644 COPYRIGHT "${pkgdir}/usr/share/licenses/${pkgname}/COPYRIGHT"
}
