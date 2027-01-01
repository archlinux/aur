# Maintainer: Ben Leynen <leynenben@gmail.com>

pkgname=strata-app
_pkgname=strata
_binaryname=strata-desktop
pkgdesc="Strata Desktop - Local inference engine and GUI for frontier AI models"
pkgver=0.2.49
pkgrel=1
arch=('x86_64')
url="https://github.com/Niko1221/Strata"
license=('MIT')
# the bundled CPython, its wheels and the harness's prebuilt node addons are
# shipped as upstream stages them: stripping or dropping static libs would
# change files that upstream's bundle manifests record by digest.
# !lto: makepkg's -flto=auto turns the C objects of the ring crate into GCC
# LTO bytecode, which rust-lld can't link (undefined ring_core_* symbols);
# cargo's own lto = true from Cargo.toml still applies
options=('!strip' '!debug' 'staticlibs' '!lto')
depends=(
    'gcc-libs'
    'glibc'
    'gtk3'
    'hicolor-icon-theme'
    'libayatana-appindicator'
    'webkit2gtk-4.1'
)
# no nodejs/npm/corepack: the pinned Node below provides all three
makedepends=(
    'cargo'
    'git'
    'python'
)
optdepends=(
    'nvidia-utils: GPU detection for the NVIDIA (CUDA) engine'
    'rocminfo: GPU detection for the AMD (HIP) engine'
)
conflicts=("${pkgname}-bin")

# Upstream pins, written by ./update-pins.sh from Strata's source at the
# release tag (run by `make sources`); the checksums are upstream's
# recorded digests.
#
# DeepSeek Harness commit staged into the app, from
# app/desktop/harness-pin.json (stage-harness.mjs applies Strata's patches)
_harness_commit=571902028a75c64c1d767f4ae5fd099485f0ddf0
# standalone CPython, from PBS_RELEASE / PYTHON_VERSION / PYTHON_PINS in
# tools/packaging/package_terminal.py
_pbs_release=20261009
_python_version=3.12.15
_pbs_sha256=5864001bf969db329fadc2b654c4878c6027d170c6bd77e28f88666260bcaf63
# Node, from STRATA_NODE_VERSION / digest_for in
# app/desktop/scripts/fetch-node.sh at the release tag. The app runs its host
# and the harness on it, and the harness's native addons (node-pty, koffi, ...)
# are compiled for the Node that builds them, so the same Node is used for the
# build and shipped as the runtime: the addon ABI always matches, a system
# nodejs upgrade can't break the app, and it's the version upstream tests
_node_version=24.24.0
_node_sha256=dde10a3a9dc4b3a942ecd0aef322dd9ed3ad869eebe7988cfba8101efd6ea937
# makepkg's checksums (a git archive of the ref) of the two git sources, which
# have no upstream digest; they make a moved tag fail the build
_src_sha256=cf12cd3fad0529ad825e4ac6645e2f9854611764d1a961d0e0b0c7ce796a0302
_harness_sha256=0828e92122ddbae364d23b85b76ca24dd83de726734d43845a4c1b2c42f399c2

_pbs_file="cpython-${_python_version}_${_pbs_release}-x86_64-unknown-linux-gnu-install_only.tar.gz"
_node_dir="node-v${_node_version}-linux-x64"

source=(
    "${pkgname}-src::git+${url}.git#tag=v${pkgver}"
    "${pkgname}-harness::git+https://github.com/deepseek-ai/deepseek-harness.git#commit=${_harness_commit}"
    "${_pbs_file}::https://github.com/astral-sh/python-build-standalone/releases/download/${_pbs_release}/cpython-${_python_version}%2B${_pbs_release}-x86_64-unknown-linux-gnu-install_only.tar.gz"
    "https://nodejs.org/dist/v${_node_version}/${_node_dir}.tar.gz"
    "${_binaryname}.desktop"
    "disable-app-updater.patch"
)
# package_terminal.py verifies and unpacks the interpreter itself
noextract=("${_pbs_file}")
# not maintained with updpkgsums: the pinned ones come from update-pins.sh
sha256sums=("${_src_sha256}"
            "${_harness_sha256}"
            "${_pbs_sha256}"
            "${_node_sha256}"
            'bccf986eb5de114e7ae8faa9917116d932b87be578cd5e165888d393c27eee1b'
            '678e5933f3814466d71bdcdc74038fd541ffcf1564f425e2a3f08ef3fb17f8d7')

_env() {
    export PATH="${srcdir}/${_node_dir}/bin:${PATH}"
    export CARGO_HOME="${srcdir}/cargo-home"
    export npm_config_cache="${srcdir}/npm-cache"
    export COREPACK_HOME="${srcdir}/corepack-home"
    export COREPACK_ENABLE_DOWNLOAD_PROMPT=0
    export npm_config_store_dir="${srcdir}/pnpm-store"
}

prepare() {
    _env

    cd "${srcdir}/${pkgname}-src"
    # the in-app updater would try to replace /usr/bin/strata-desktop with the
    # release AppImage; point users to pacman instead
    patch -Np1 -i "${srcdir}/disable-app-updater.patch"

    # upstream's release bump (0.2.32 -> 0.2.33) also rewrote the unrelated
    # time-macros entry of Cargo.lock to 0.2.33, a version that doesn't exist
    # (time 0.3.55 requires =0.2.32; the checksum left in place is 0.2.32's), so
    # --locked refuses the lock. Restore it; a no-op once upstream fixes the lock
    sed -i '/^name = "time-macros"$/{n;s/^version = "0\.2\.33"$/version = "0.2.32"/}' \
        app/desktop/src-tauri/Cargo.lock

    npm ci --prefix app/host
    npm ci --prefix app/desktop
    cargo fetch --locked --manifest-path app/desktop/src-tauri/Cargo.toml

    cd "${srcdir}/${pkgname}-harness"
    corepack pnpm install --frozen-lockfile
}

build() {
    _env
    local _src="${srcdir}/${pkgname}-src"

    # DeepSeek Harness: built, then staged by upstream's script (pnpm deploy
    # --prod, pruned, booted once as a check) into resources/harness
    cd "${srcdir}/${pkgname}-harness"
    corepack pnpm run build:artifacts
    node "${_src}/app/desktop/scripts/stage-harness.mjs" --src "${srcdir}/${pkgname}-harness"

    # Control: upstream's Terminal bundle (pinned CPython plus hash-locked
    # wheels), staged into resources/control
    cd "${_src}"
    rm -rf "${srcdir}/control-out"
    python tools/packaging/package_terminal.py --out "${srcdir}/control-out" --cache "${srcdir}"
    python app/desktop/scripts/stage-control.py --archive "${srcdir}"/control-out/strata-terminal-*.tar.gz

    # UI, then the Tauri shell; bundling is skipped, package() lays out the
    # resources the way upstream's deb/AppImage does
    npm --prefix app/host run build
    cd app/desktop
    npm exec -- tauri build --no-bundle -- --locked
}

package() {
    local _src="${srcdir}/${pkgname}-src"
    local _tauri="${_src}/app/desktop/src-tauri"
    # the shell looks for its resources at ../lib/Strata relative to itself
    local _res="${pkgdir}/usr/lib/Strata"

    install -D -m0755 "${_tauri}/target/release/${_binaryname}" "${pkgdir}/usr/bin/${_binaryname}"

    install -d "${_res}/host"
    cp -a "${_src}/app/host/dist" "${_src}/app/host/server" "${_res}/host/"
    install -m0644 "${_src}/app/host/package.json" "${_res}/host/package.json"
    cp -a "${_tauri}/resources/control" "${_tauri}/resources/harness" "${_res}/"
    rm -f "${_res}/control/.gitignore" "${_res}/harness/.gitignore"

    # the pinned Node the harness was built with (see _node_version)
    install -D -m0755 "${srcdir}/${_node_dir}/bin/node" "${_res}/node/node"

    install -D -m0644 "${srcdir}/${_binaryname}.desktop" "${pkgdir}/usr/share/applications/${_binaryname}.desktop"
    install -D -m0644 "${_tauri}/icons/32x32.png" "${pkgdir}/usr/share/icons/hicolor/32x32/apps/${_binaryname}.png"
    install -D -m0644 "${_tauri}/icons/64x64.png" "${pkgdir}/usr/share/icons/hicolor/64x64/apps/${_binaryname}.png"
    install -D -m0644 "${_tauri}/icons/128x128.png" "${pkgdir}/usr/share/icons/hicolor/128x128/apps/${_binaryname}.png"
    install -D -m0644 "${_tauri}/icons/128x128@2x.png" "${pkgdir}/usr/share/icons/hicolor/256x256/apps/${_binaryname}.png"
    install -D -m0644 "${_tauri}/icons/icon.png" "${pkgdir}/usr/share/icons/hicolor/512x512/apps/${_binaryname}.png"

    install -D -m0644 "${_src}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -D -m0644 "${srcdir}/${pkgname}-harness/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.deepseek-harness"
    install -D -m0644 "${srcdir}/${_node_dir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.nodejs"
}
