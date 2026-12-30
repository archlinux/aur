# Maintainer: Glucy2 <glucy-2@outlook.com>

pkgname=lapower
pkgver="0.4.1"
pkgrel="1"
pkgdesc="Desktop companion for WITRN USB power meters and POWER-Z KM003C/KM002C"
arch=('x86_64')
url="https://github.com/KHWLGH/laPower"
license=('GPL-3.0-only')
depends=('glibc' 'gcc-libs' 'systemd-libs' 'libxcb' 'libxkbcommon' 'libxkbcommon-x11'
         'vulkan-icd-loader' 'hicolor-icon-theme')
makedepends=('cargo' 'cmake' 'nasm' 'pkgconf' 'fontconfig' 'freetype2' 'wayland')
optdepends=('vulkan-driver: GPU rendering via Vulkan'
            'wayland: Wayland session'
            'xdg-desktop-portal: native file dialogs'
            'noto-fonts-cjk: CJK text in the UI and video report export'
            'ttf-dejavu: Latin text in the UI and video report export')
# app/src/fonts.rs and the video report tests require at least one installed Latin font.
checkdepends=('ttf-dejavu')
# aws-lc-sys and openh264-sys2 compile C/C++ into static libraries; with makepkg's default LTO
# flags those hold GCC LTO bytecode, which the lld that rustc links with cannot read.
options=('!lto')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('46657e887a0cf89d890a09af9dfb2750707593d4a4bd0ad37db463f5748f0d6e')

prepare() {
    export RUSTUP_TOOLCHAIN=stable
    cd "${srcdir}/laPower-${pkgver}"
    cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
    export RUSTUP_TOOLCHAIN=stable
    # Keep the target dir in $srcdir whatever the user's cargo config says (build.target-dir).
    export CARGO_TARGET_DIR="${srcdir}/target"
    cd "${srcdir}/laPower-${pkgver}"
    cargo build --frozen --release -p lapower --bin lapower
}

check() {
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR="${srcdir}/target"
    cd "${srcdir}/laPower-${pkgver}"
    cargo test --frozen --release
}

package() {
    cd "${srcdir}/laPower-${pkgver}"
    install -Dm0755 "${srcdir}/target/release/lapower" "${pkgdir}/usr/bin/lapower"

    install -Dm0644 app/icons/icon.png \
        "${pkgdir}/usr/share/icons/hicolor/512x512/apps/io.github.khwlgh.lapower.png"
    install -Dm0644 /dev/stdin "${pkgdir}/usr/share/applications/io.github.khwlgh.lapower.desktop" <<'EOF'
[Desktop Entry]
Type=Application
Name=laPower
Comment=USB power monitoring and USB-PD analysis
Exec=lapower
Icon=io.github.khwlgh.lapower
Terminal=false
Categories=Utility;Electronics;
StartupWMClass=io.github.khwlgh.lapower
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
