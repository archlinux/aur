# Maintainer: jinzhongjia <mail@nvimer.org>

pkgname=terax
pkgver=1.0.1
pkgrel=1
pkgdesc="Lightweight AI-native terminal emulator (ADE) built with Tauri 2 and React"
arch=('x86_64')
url="https://github.com/crynta/terax-ai"
license=('Apache-2.0')
depends=(
    'webkit2gtk-4.1'
    'gtk3'
    'libsoup3'
    'cairo'
    'glib2'
    'gdk-pixbuf2'
    'libgcc'
    'glibc'
    'hicolor-icon-theme'
)
makedepends=(
    'rust'
    'cargo'
    'nodejs'
    'pnpm'
    'pkgconf'
    'zig'
)
optdepends=(
    'mesa: hardware-accelerated rendering'
    'adwaita-icon-theme: fallback icon theme'
)
provides=('terax')
conflicts=('terax-bin')
options=('!lto' '!debug' '!strip')

source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz"
        "libghostty-vt-1.1.0.tar.gz::https://release.files.ghostty.org/libghostty-vt/1.1.0/libghostty-vt-1.1.0.tar.gz"
        "libghostty-vt-1.1.0-deps.tar.gz::https://release.files.ghostty.org/libghostty-vt/1.1.0/libghostty-vt-1.1.0-deps.tar.gz")
sha256sums=('b128c3e1cff11b47c9feb76d19a6de5220886bf090b41a9e5c8a7ed186f1a9c2'
            'e6bc7f1299b57c74c61fbf8d8a05cc102974d0a848731dae568bb7a362eee570'
            'a4165a3ad16193a0740eb77d1b1379d43cfd90f42d42a89bf74ce21794eb5ac8')

prepare() {
    cd "${srcdir}/terax-ai-${pkgver}"
    export npm_config_cache="${srcdir}/.npm-cache"

    # @tailwindcss/oxide walks parent dirs to find a .git boundary and
    # then honors that repo's .gitignore. The AUR package repo's
    # .gitignore is `*` (ignore everything but PKGBUILD/.SRCINFO), which
    # silently excludes the entire upstream source tree from utility
    # scanning, producing CSS with zero Tailwind utilities. Plant a
    # local .git marker so oxide stops climbing at this directory.
    mkdir -p .git
    : > .git/HEAD

    # pnpm 11 makes blocked dependency build scripts a hard error
    # (ERR_PNPM_IGNORED_BUILDS). Upstream's pnpm-workspace.yaml only carries a
    # bogus `allowBuilds:` placeholder (not a real pnpm key), so esbuild and msw
    # stay blocked and `pnpm install` aborts. The `onlyBuiltDependencies`
    # allow-list is also ignored under --frozen-lockfile (frozen mode honors the
    # empty list baked into pnpm-lock.yaml, not the workspace file). Approve the
    # build scripts explicitly with --config.dangerouslyAllowAllBuilds so the
    # install can run them: esbuild's postinstall links its native binary (which
    # vite needs to bundle the frontend); msw's is a test-only stub. Safe here —
    # the source is a pinned, checksum-verified release tarball.
    pnpm install --frozen-lockfile --config.dangerouslyAllowAllBuilds=true
}

build() {
    cd "${srcdir}/terax-ai-${pkgver}"
    export npm_config_cache="${srcdir}/.npm-cache"
    # Native VT crate builds against the pinned libghostty-vt inputs from source.
    export TERAX_GHOSTTY_SRC="${srcdir}/libghostty-vt-1.1.0"
    export TERAX_GHOSTTY_DEPS="${srcdir}/libghostty-vt-1.1.0-deps"
    # Keep cargo state in $srcdir rather than the builder's ~/.cargo, and strip
    # the crate-registry, rustc-sysroot and source paths that panic messages
    # would otherwise embed in the binary.
    export CARGO_HOME="${srcdir}/.cargo"
    export RUSTFLAGS="${RUSTFLAGS} --remap-path-prefix=${srcdir}/terax-ai-${pkgver}=/build/terax --remap-path-prefix=${CARGO_HOME}/registry=/cargo-registry --remap-path-prefix=${CARGO_HOME}/git=/cargo-git --remap-path-prefix=$(rustc --print sysroot)=/rust-toolchain"
    pnpm exec tauri build --no-bundle
}

package() {
    cd "${srcdir}/terax-ai-${pkgver}"

    install -Dm755 "src-tauri/target/release/terax" \
        "${pkgdir}/usr/bin/terax"

    local _triple
    _triple=$(rustc -vV | sed -n 's/^host: //p')
    install -Dm755 "src-tauri/binaries/terax-cli-${_triple}" \
        "${pkgdir}/usr/bin/terax-cli"

    local _icondir="${pkgdir}/usr/share/icons/hicolor"
    install -Dm644 "src-tauri/icons/32x32.png"      "${_icondir}/32x32/apps/terax.png"
    install -Dm644 "src-tauri/icons/64x64.png"      "${_icondir}/64x64/apps/terax.png"
    install -Dm644 "src-tauri/icons/128x128.png"    "${_icondir}/128x128/apps/terax.png"
    install -Dm644 "src-tauri/icons/128x128@2x.png" "${_icondir}/256x256/apps/terax.png"
    install -Dm644 "src-tauri/icons/icon.png"       "${_icondir}/512x512/apps/terax.png"

    install -Dm644 /dev/stdin "${pkgdir}/usr/share/applications/terax.desktop" <<'EOF'
[Desktop Entry]
Type=Application
Name=Terax
Comment=AI-native terminal emulator
Exec=terax
Icon=terax
Terminal=false
Categories=Development;System;TerminalEmulator;
StartupWMClass=terax
EOF

    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
