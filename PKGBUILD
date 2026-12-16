# Maintainer: Nicolas Audouin-Dubreuil <nicolas@audouindubreuil.fr>
# Contributor: Nicolas Audouin-Dubreuil <nicolas@audouindubreuil.fr>
# strata-manager-git: development version, tracks upstream HEAD

pkgname=strata-manager-git
pkgver=0.2.68.r0.gb6f4a9ef88
pkgrel=1
pkgdesc="Desktop manager for the official Strata runtime (Tauri v2 app, development version)"
arch=('x86_64')
url="https://github.com/hongfaqiu/strata-manager"
license=('MIT')

# IMPORTANT: do NOT build with makepkg's default LTO option.
# makepkg injects -flto=auto into CFLAGS/CXXFLAGS/LDFLAGS. The ring crate
# bundles C/asm code that then becomes GCC LTO bytecode, which fails to link
# with undefined ring_core_* symbols. Keeping !lto is what fixes the build.
# !debug: release Rust builds are stripped (no debug symbols); the auto debug
# subpackage would be empty and, worse, conflicts across -bin/-git/source
# variants (same /usr/lib/debug/usr/bin/* paths, different package names).
options=(!lto !debug)

depends=(
  'webkit2gtk-4.1'
  'libayatana-appindicator'
  'gtk3'
  'librsvg'
  'gcr'
  'openssl'
  'dbus'
  'xdg-utils'
  'libsecret'
  'p11-kit'
  'libcap-ng'
  'python-dbus'
  'sqlite'
)

optdepends=(
  'gnome-keyring: Secret Service backend for credential storage (GNOME)'
  'kwallet: Secret Service backend for credential storage (KDE Plasma)'
  'keepassxc: Secret Service backend for credential storage (alternative)'
)

makedepends=('git' 'rust' 'pnpm' 'nodejs' 'patchelf' 'curl' 'gettext')

provides=('strata-manager')
conflicts=('strata-manager' 'strata-manager-bin')

source=('git+https://github.com/hongfaqiu/strata-manager.git')
sha256sums=('SKIP')

pkgver() {
  cd "${srcdir}/strata-manager"
  local tag
  tag=$(git describe --tags --match 'v[0-9]*' --abbrev=0 2>/dev/null || echo v0.0.0)
  printf '%s.r%s.g%s\n' "${tag#v}" "$(git rev-list --count "${tag}..HEAD")" "$(git rev-parse --short HEAD)"
}

prepare() {
  cd "${srcdir}/strata-manager"
}

build() {
  cd "${srcdir}/strata-manager"

  # Environment for a memory-constrained build (single job, no LTO)
  export CARGO_BUILD_JOBS=1
  export CARGO_TERM_COLOR=never
  export CARGO_PROFILE_RELEASE_LTO=false
  export CARGO_PROFILE_RELEASE_CODEGEN_UNITS=16

  # Belt and braces in addition to options=(!lto): strip any -flto flag that
  # a custom makepkg.conf could still inject into the C toolchain flags.
  export CFLAGS="${CFLAGS//-flto=auto/}"
  export CXXFLAGS="${CXXFLAGS//-flto=auto/}"
  export LDFLAGS="${LDFLAGS//-flto=auto/}"
  export CFLAGS="${CFLAGS//-flto/}"
  export CXXFLAGS="${CXXFLAGS//-flto/}"
  export LDFLAGS="${LDFLAGS//-flto/}"

  # Arch's rustc passes -fuse-ld=lld by default. Force the GNU BFD linker,
  # which reliably links ring and sqlite3 (GCC: last -fuse-ld wins).
  export RUSTFLAGS="${RUSTFLAGS:+${RUSTFLAGS} }-C link-arg=-fuse-ld=bfd"

  # Install JS dependencies
  pnpm install --frozen-lockfile

  # Build the frontend
  echo "Building frontend..."
  pnpm -w build

  # Build the sidecar (strata-supervisor) from workspace root
  local _target="${CARCH}-unknown-linux-gnu"

  echo "Building strata-supervisor sidecar..."
  cargo build --locked --release -p strata-supervisor --target "${_target}"

  # Copy the sidecar to binaries/ directory for Tauri
  echo "Installing strata-supervisor sidecar..."
  mkdir -p apps/desktop/src-tauri/binaries
  cp "target/${_target}/release/strata-supervisor" \
     "apps/desktop/src-tauri/binaries/strata-supervisor-${_target}"

  # Build the Tauri binary with custom-protocol feature
  echo "Building strata-manager binary..."
  cargo build --locked --release --features custom-protocol \
    --manifest-path apps/desktop/src-tauri/Cargo.toml \
    --target "${_target}" \
    --target-dir apps/desktop/src-tauri/target
}

package() {
  cd "${srcdir}/strata-manager"

  local _target="${CARCH}-unknown-linux-gnu"

  # Binaries. Tauri resolves the sidecar from the directory of the main
  # executable, so both live in /usr/bin (and Arch packaging guidelines
  # require ELF files outside of /opt).
  install -Dm755 "apps/desktop/src-tauri/target/${_target}/release/strata-manager" \
    "${pkgdir}/usr/bin/strata-manager"
  install -Dm755 "apps/desktop/src-tauri/binaries/strata-supervisor-${_target}" \
    "${pkgdir}/usr/bin/strata-supervisor"

  # Icons
  install -Dm644 "apps/desktop/src-tauri/icons/32x32.png" \
    "${pkgdir}/usr/share/icons/hicolor/32x32/apps/strata-manager.png"
  install -Dm644 "apps/desktop/src-tauri/icons/64x64.png" \
    "${pkgdir}/usr/share/icons/hicolor/64x64/apps/strata-manager.png"
  install -Dm644 "apps/desktop/src-tauri/icons/128x128.png" \
    "${pkgdir}/usr/share/icons/hicolor/128x128/apps/strata-manager.png"
  install -Dm644 "apps/desktop/src-tauri/icons/128x128@2x.png" \
    "${pkgdir}/usr/share/icons/hicolor/256x256/apps/strata-manager.png"
  install -Dm644 "apps/desktop/src-tauri/icons/icon.png" \
    "${pkgdir}/usr/share/icons/hicolor/512x512/apps/strata-manager.png"

  # Desktop entry
  install -d "${pkgdir}/usr/share/applications"
  cat > "${pkgdir}/usr/share/applications/io.strata.manager.desktop" <<'EOF'
[Desktop Entry]
Name=Strata Manager
Comment=Desktop manager for the official Strata runtime
Exec=strata-manager
Icon=strata-manager
Terminal=false
Type=Application
Categories=Development;
StartupWMClass=strata-manager
EOF

  # License
  install -Dm644 LICENSE \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
