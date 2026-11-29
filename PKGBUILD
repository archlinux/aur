# Maintainer: Glucy2 <glucy-2@outlook.com>

pkgname=vento
pkgver="8"
pkgrel="1"
pkgdesc="Fast, fluid VNC/RDP remote desktop client (Linux client)"
# Upstream only builds and ships the Linux client for x86_64 (FFmpeg/dav1d assembly, release Dockerfile).
arch=('x86_64')
url="https://pgaskin.net/vento"
license=('GPL-3.0-or-later')
depends=('glibc' 'gcc-libs' 'zlib')
makedepends=('cargo' 'clang' 'git' 'meson' 'nasm' 'ninja' 'perl' 'python')
optdepends=(
    'vulkan-driver: window rendering (Vulkan)'
    'vulkan-icd-loader: window rendering (Vulkan)'
    'libglvnd: window rendering (OpenGL fallback)'
    'wayland: Wayland session'
    'libx11: X11 session'
    'libxcb: X11 session'
    'libva: hardware video decoding'
    'libpulse: audio'
    'pipewire: audio'
    'alsa-lib: audio'
)
# Arch LTO flags and clang (required by upstream for RealVNC's host layer) are
# not a tested combination; upstream's release build uses none of them.
options=('!lto' '!debug')

# Tag archives do not contain the submodules (third_party/), so clone instead.
# Each submodule is pinned by its gitlink in the tag; they are fetched in prepare().
source=("${pkgname}::git+https://github.com/pgaskin/vento.git#tag=v${pkgver}")

sha256sums=('SKIP')

prepare() {
    export RUSTUP_TOOLCHAIN=stable
    cd "${srcdir}/${pkgname}"

    # Same steps as upstream's release workflow (.github/workflows/release.yml).
    git submodule update --init --depth 1 --recommend-shallow
    # RealVNC's host half needs mcpelauncher-linker's own nested submodules.
    git -C third_party/mcpelauncher-linker submodule update --init --depth 1

    # Same as linux/Dockerfile: apply patches/<name>/*.patch to third_party/<name>.
    # Skip a series that is already applied so prepare() can be rerun.
    local dir name patches
    for dir in patches/*/; do
        name=${dir%/}
        name=${name##*/}
        patches=("${PWD}/${dir}"*.patch)
        if git -C "third_party/${name}" apply --check "${patches[0]}" 2>/dev/null; then
            for patch in "${patches[@]}"; do
                git -C "third_party/${name}" apply "${patch}"
            done
        elif git -C "third_party/${name}" apply -R --check "${patches[-1]}" 2>/dev/null; then
            :
        else
            error "third_party/${name} is neither at its pinned commit nor patched"
            return 1
        fi
    done

    # GnuTLS and nettle are release tarballs pinned (with SHA-256) in
    # backends/crypto-sources.txt. Fetch them here so build() needs no network.
    python backends/fetch-crypto-sources.py

    # linux/ is a workspace of its own, with its own Cargo.lock.
    cargo fetch --locked --manifest-path linux/Cargo.toml --target "$(rustc --print host-tuple)"
}

build() {
    export RUSTUP_TOOLCHAIN=stable
    # Keep the target dir in $srcdir whatever the user's cargo config says (build.target-dir).
    export CARGO_TARGET_DIR="${srcdir}/target"
    # RealVNC's host layer only builds with clang; upstream's release build uses it everywhere.
    export CC=clang CXX=clang++
    cd "${srcdir}/${pkgname}/linux"
    cargo build --frozen --release
}

check() {
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR="${srcdir}/target"
    export CC=clang CXX=clang++
    cd "${srcdir}/${pkgname}/linux"
    # gui::zerocopy's tests use the real GPU and VA-API; run in parallel they
    # segfault at process exit (after all pass) on machines with a GPU.
    cargo test --frozen --release -- --test-threads=1
}

package() {
    local release="${srcdir}/target/release"
    # build.rs puts lib/ three levels above OUT_DIR, which cargo now nests one
    # level deeper than it assumes: it lands in build/lib, not lib.
    local libdir="${release}/build/lib"

    # The binary finds its backends through the rpath $ORIGIN/lib, so install
    # upstream's tree as a whole and link the binary into PATH.
    install -Dm0755 "${release}/vento" "${pkgdir}/usr/lib/${pkgname}/vento"
    install -Dm0755 -t "${pkgdir}/usr/lib/${pkgname}/lib" "${libdir}"/libvento_*.so
    install -dm0755 "${pkgdir}/usr/bin"
    ln -s "../lib/${pkgname}/vento" "${pkgdir}/usr/bin/vento"

    install -Dm0644 "${srcdir}/${pkgname}/linux/metadata/icon.png" \
        "${pkgdir}/usr/share/icons/hicolor/512x512/apps/vento.png"
    # The window's Wayland app_id is "vento".
    install -Dm0644 /dev/stdin "${pkgdir}/usr/share/applications/vento.desktop" <<'EOF'
[Desktop Entry]
Type=Application
Name=Vento
Comment=Fast, fluid VNC/RDP remote desktop client
Exec=vento
Icon=vento
Terminal=false
Categories=Network;RemoteAccess;
StartupWMClass=vento
EOF

    install -Dm0644 "${srcdir}/${pkgname}/README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
    install -Dm0644 "${srcdir}/${pkgname}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
