# Maintainer: Echo J. <aidas957 at gmail dot com>
# Contributor: Paragoumba <aur at paragoumba dot fr>
# Contributor: Renaud Littolff <rlittolff@gmail.com>

# shellcheck shell=bash disable=SC2034,SC2164

_electron=electron
pkgname=proton-pass
pkgver=1.46.0
pkgrel=3
pkgdesc="Open-source and secure identity manager"
arch=('aarch64' 'x86_64')
url="https://proton.me/pass"
license=('GPL-3.0-or-later')
depends=('bash' 'glibc' "${_electron}" 'libgcc' 'libxkbcommon')
makedepends=('go-yq' 'nodejs' 'pnpm' 'rust')
conflicts=('proton-pass-bin')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/ProtonMail/WebClients/archive/refs/tags/${pkgname}@${pkgver}.tar.gz"
        "proton-pass.desktop")
sha256sums=('268a4733edaa1387cb8f13005cc97504f179f4c1b7088b3ee94891e13958859e'
            '1c5c6373a3e3be71e34e42fa6c7486601f04a645763496c5a808bc843456e0fc')

prepare() {
    cd WebClients-${pkgname}-${pkgver}

    # HACK: Patch out the resolution of problematic tpe packages
    yq -i '.packages |= with_entries(select(.key | test("@tpe/") | not))' pnpm-lock.yaml

    # Bypass pass-desktop-native build script (removes npm/rustup requirement and Rust target hardcoding)
    sed -i 's@build"@build:napi \&\& pnpm run build:host"@' applications/pass-desktop/package.json

    # Freeze the lockfile when building the Rust components (likely helps with reproducible builds)
    sed -i -e 's@\(host --release\)@\1 --locked@' -e 's@\(--no-js\)@\1 -- --locked@' applications/pass-desktop/native/package.json

    # Skip electron-forge in build step (needed for .asar size improvement below)
    sed -i 's@ && electron-forge package@@' applications/pass-desktop/package.json

    # HACK: Make the tray icon work under system Electron
    sed -i 's@process.resourcesPath@"/usr/share/proton-pass"@' applications/pass-desktop/src/main.ts
}

build() {
    cd WebClients-${pkgname}-${pkgver}/applications/pass-desktop

    # preinstall script is ran from a mysterious missing utilities directory (that's why --ignore-scripts is needed)
    # Also improved package filtering/registry config idea was taken from proton-mail PKGBUILD
    pnpm install --frozen-lockfile --no-runtime --ignore-scripts \
        --filter "proton-pass-desktop..." \
        --filter "@proton-pass-desktop/native..." \
        --config.@protontech:registry="https://registry.npmjs.org/"

    # pnpm run arguments must not go after the command name (https://pnpm.io/13.x/cli/run#options)
    pnpm run \
        --filter proton-pass-desktop \
        --config.@protontech:registry="https://registry.npmjs.org/" \
        build:desktop

    # HACK: Move Rust target directory to avoid asset-relocator including it (reduces size of .asar file)
    {
        mv native/target ../rust-target
        pnpm exec cross-env-shell NODE_ENV=production electron-forge package
        mv ../rust-target native/target
    }
}

package() {
    cd WebClients-${pkgname}-${pkgver}/applications/pass-desktop

    # Copy the main application archive/assets
    install -d "${pkgdir}"/usr/share/${pkgname}
    cp -ar "out/Proton Pass-linux-"*/resources/* -t "${pkgdir}"/usr/share/${pkgname}

    # Set up the wrapper script
    install -d "${pkgdir}"/usr/bin
    echo -e "#"'!'"/bin/bash\n\nexec /usr/bin/${_electron} /usr/share/proton-pass/app.asar \"\$@\"" \
        | tee "${pkgdir}"/usr/bin/${pkgname} > /dev/null
    chmod +x "${pkgdir}"/usr/bin/${pkgname}

    # Copy the desktop file (and associated icon)
    install -Dm644 assets/logo.svg "${pkgdir}"/usr/share/pixmaps/${pkgname}.svg
    install -Dm644 "${srcdir}"/${pkgname}.desktop -t "${pkgdir}"/usr/share/applications
}
