# Maintainer: Sibren Vasse <arch@sibrenvasse.nl>
# Contributor: Ilya Gulya <ilyagulya@gmail.com>

pkgname="deezer"
pkgver=8.0.10
pkgrel=3

# Keep this in sync with the formatter version used by aunetx/deezer-linux.
# The upstream patches are easier to apply when the extracted Deezer JS/HTML
# has been formatted with the same Prettier version.
_prettier_ver=3.10.2
_mpris_ver=2.2.4

# Commit hash for aunetx/deezer-linux patches.
_patch_commit=22b2b8e1c041ff8d74d76288c8a708c7b73fa136

pkgdesc="A proprietary music streaming service"
arch=('any')
url="https://www.deezer.com/"
license=('LicenseRef-Deezer')
depends=('electron44' 'hicolor-icon-theme' 'xdg-utils')
provides=('deezer')
makedepends=('7zip' 'asar' 'imagemagick' 'nodejs' 'npm')

source=(
    "$pkgname-$pkgver-setup.exe::https://www.deezer.com/desktop/download/artifact-win32-x86-$pkgver"
    "$pkgname-desktop.desktop"
    "deezer-desktop"
    "prettierrc.json"
    "LICENSE"

    # Download the exact Prettier tarball
    "prettier-${_prettier_ver}.tgz::https://registry.npmjs.org/prettier/-/prettier-${_prettier_ver}.tgz"

    "mpris-service-${_mpris_ver}.tgz::https://registry.npmjs.org/@jellybrick/mpris-service/-/mpris-service-${_mpris_ver}.tgz"
    "mpris-package.json"
    "mpris-package-lock.json"

    # Upstream patches, pinned to one upstream commit
    "01-start-in-tray-${_patch_commit}.patch::https://raw.githubusercontent.com/aunetx/deezer-linux/${_patch_commit}/patches/01-start-in-tray.patch"
    "02-start-without-tray-${_patch_commit}.patch::https://raw.githubusercontent.com/aunetx/deezer-linux/${_patch_commit}/patches/02-start-without-tray.patch"
    "03-disable-auto-updater-${_patch_commit}.patch::https://raw.githubusercontent.com/aunetx/deezer-linux/${_patch_commit}/patches/03-disable-auto-updater.patch"
    "04-remove-os-information-${_patch_commit}.patch::https://raw.githubusercontent.com/aunetx/deezer-linux/${_patch_commit}/patches/04-remove-os-information.patch"
    "05-mpris-${_patch_commit}.patch::https://raw.githubusercontent.com/aunetx/deezer-linux/${_patch_commit}/patches/05-provide-metadata-mpris.patch"
    "06-control-log-level-${_patch_commit}.patch::https://raw.githubusercontent.com/aunetx/deezer-linux/${_patch_commit}/patches/06-control-log-level.patch"
    "07-improve-responsiveness-${_patch_commit}.patch::https://raw.githubusercontent.com/aunetx/deezer-linux/${_patch_commit}/patches/07-improve-responsiveness.patch"
    "08-hide-offline-banner-${_patch_commit}.patch::https://raw.githubusercontent.com/aunetx/deezer-linux/${_patch_commit}/patches/08-hide-offline-banner.patch"
    "09-disable-animations-${_patch_commit}.patch::https://raw.githubusercontent.com/aunetx/deezer-linux/${_patch_commit}/patches/09-disable-animations.patch"
    "10-disable-notifications-${_patch_commit}.patch::https://raw.githubusercontent.com/aunetx/deezer-linux/${_patch_commit}/patches/10-disable-notifications.patch"
    "12-adjust-volume-on-wheel-${_patch_commit}.patch::https://raw.githubusercontent.com/aunetx/deezer-linux/${_patch_commit}/patches/12-adjust-volume-on-wheel.patch"
    "13-disable-hardware-acceleration-${_patch_commit}.patch::https://raw.githubusercontent.com/aunetx/deezer-linux/${_patch_commit}/patches/13-disable-hardware-acceleration.patch"
    "15-sync-theme-${_patch_commit}.patch::https://raw.githubusercontent.com/aunetx/deezer-linux/${_patch_commit}/patches/15-sync-theme.patch"
    "16-custom-theme-${_patch_commit}.patch::https://raw.githubusercontent.com/aunetx/deezer-linux/${_patch_commit}/patches/16-custom-theme.patch"
    "18-offline-downloads-${_patch_commit}.patch::https://raw.githubusercontent.com/aunetx/deezer-linux/${_patch_commit}/patches/18-offline-downloads.patch"
    "19-reload-page-${_patch_commit}.patch::https://raw.githubusercontent.com/aunetx/deezer-linux/${_patch_commit}/patches/19-reload-page.patch"

    # Local fixes for this package
    "98-guard-shutdown-ipc.patch"
    "99-systray-icon.patch"

    # CSS themes and a template
    "everforest-${_patch_commit}.css::https://raw.githubusercontent.com/aunetx/deezer-linux/${_patch_commit}/themes/everforest.css"
    "gruvbox-${_patch_commit}.css::https://raw.githubusercontent.com/aunetx/deezer-linux/${_patch_commit}/themes/gruvbox.css"
    "liquid-glass-${_patch_commit}.css::https://raw.githubusercontent.com/aunetx/deezer-linux/${_patch_commit}/themes/liquid-glass.css"
    "matrix-${_patch_commit}.css::https://raw.githubusercontent.com/aunetx/deezer-linux/${_patch_commit}/themes/matrix.css"
    "monokai-${_patch_commit}.css::https://raw.githubusercontent.com/aunetx/deezer-linux/${_patch_commit}/themes/monokai.css"
    "nord-${_patch_commit}.css::https://raw.githubusercontent.com/aunetx/deezer-linux/${_patch_commit}/themes/nord.css"
    "primer-${_patch_commit}.css::https://raw.githubusercontent.com/aunetx/deezer-linux/${_patch_commit}/themes/primer.css"
    "solarized-${_patch_commit}.css::https://raw.githubusercontent.com/aunetx/deezer-linux/${_patch_commit}/themes/solarized.css"
    "synthwave-${_patch_commit}.css::https://raw.githubusercontent.com/aunetx/deezer-linux/${_patch_commit}/themes/synthwave.css"
    "template-${_patch_commit}.css::https://raw.githubusercontent.com/aunetx/deezer-linux/${_patch_commit}/themes/template.css"
)

noextract=(
    "mpris-service-${_mpris_ver}.tgz"
    "prettier-${_prettier_ver}.tgz"
)

sha256sums=('21215c49c3b7a3720fc8dad523cb6a384f2432fa5436e4399db8478e774dd96b'
            'c33b398d8ae279a620cf2914c806f7ee00c47519e4f404874cfd90a68fc8d80f'
            '478c42f8be70b6d88af16ea4e2cc9efaa7a4b9724093eafe7930b0557206f2b8'
            '951c80c9dc4848b31a5fcc9655b005f3a218b1ff735396168c13922ac658c83b'
            'fe9bab50ef433516105ed2f2c349736c0be87c2f75f8d18bf1f011b2115019c1'
            '1b5f00bec9340b1f41217c4a094f418c6a1401f1549b640f15404fab6a1953bb'
            '282cccb47d5b1926074e6484ea4bc5aeaa9f5cbd28db9cbf21fc7aa7b227facd'
            '094fd95f317e0bdc55eb2bfa8749d62b283a6090ef4cc8d6dcfaf68354e97339'
            '7b11dd0d4c1994fb503cb1224e4b8bc8f8002f99c523deba6b2db845b73170ef'
            '9e5a0b5725e31c1da7decb9c7b9f3c2768a8e03022e779e48cdd952be3e63f18'
            '5e742c15ade3c738e080d5ec6ececa37b4b76fb51723f6ff0dc79d37f2dc9c10'
            '9c48a0646ce33a7c3828a67f3b95d2aa44428d34b9fde3b35b53f488c08b4d63'
            '474e740b2720241a5f60d5faf8691a0b8c56345146746039c9eb3889c69df6c8'
            'e4a50e97e7bbf55526ae25f047a000b784d64a1833abd165127d6ff23816dd60'
            'c05eecb97a0ba28870820b54a5ccbc7fdc2274df14e08b3336fd659e038bcdfb'
            '9cd5cd8b7e6343d433025db6ca5cbe20209fa55e1da72d1a2fbe5e8ce93d3d28'
            '85fa8463274691b90bf9bed184333d346b30cc01a48ad214ad0d9c20f75fcd85'
            '2407a11e2c482a86fad7fb43faf1323ed61a1607fc35e064fb4bb576e1906bbc'
            '38a5057840f8ce84e4028f5bd195decc612ca5f150022ebd74aeeb91ee4e3705'
            '202f832242813724971c08024b46facfdd62360ca3262c8e2ffbee0fd38ff2ff'
            '5c1ebb5e7762cccdcaf91e9167090beda440f73519d6158fa17c50f53804f9b2'
            'b53ba9eceef0bf4a1b52bb37e36685d428c254b54a5dd406bbe2874e190a3045'
            '84c295c35ebe0c16f4ef47e7a829efc2fe8d5ab292d3e29aa736021cd6007105'
            '8364063fd316f1786870e60b39aa7901b6dfe7b4b8bce4e433c12c857a797fa1'
            'f8e964e2d2de28b53ac4ed1685cbc70967d31358c75416de713210ff1d56c4df'
            'add972689234024c3fd54a9822e61edb05a1fb2fd67f29cb80aff9e9f571a153'
            'f7ce4845f52f07aea1f64057283ac4d1bc668bf22b4f6ea31f85f10625289e8e'
            '4de4113297ee8cf246db38a02fd0ded3cb7fb013843941dccf941412a6ca5b83'
            'bb83db631c8e7b8d26cb1b50c636dec07c8954e03bf360c5dd890efc53028682'
            'f8e7a73f0a61d43a13839720f0740f60ebf3be0201100c1a32ee2077b679cd12'
            'ca54c0e7cb17e9d062857c26c4236fbaa2635ea89e6ce1927726c59bac888c7a'
            '2e095ce38317246f5d2963c6831ac312e7fa4246cdad8009574f2bf38a7db3a9'
            'afe01d616e850835ef51cc526663d793fc02e95acd10b57ea119b545086440e1'
            'ed50f72a9a1f29c96734765525ad7de4dd856363ff2114afa630592bb57fac3d'
            'd43b89d339066379ace91288e8150aef1af56f812a1a91504d0703553d275a85'
            '438e8b82bfd14efd7c5910ff52d89112c468a091f20946d886b145ccd14bc35c'
            '6e71f90ad076568c56331f41bd369b35ef067e62dba1ec8790667bffeed85b00')

_setup_prettier() {
    # Extract the prettier tarball into a stable location.
    rm -rf "$srcdir/prettier"
    mkdir -p "$srcdir/prettier"

    bsdtar -xzf "$srcdir/prettier-${_prettier_ver}.tgz" \
        -C "$srcdir/prettier" \
        --strip-components=1
}

_prettier() {
    # Wrapper around the pinned Prettier CLI.
    node "$srcdir/prettier/bin/prettier.cjs" "$@"
}

_setup_mpris() {
    # Install MPRIS support from a locked npm dependency tree.
    #
    # mpris-service itself is downloaded through source=() and verified by
    # sha256sums. The lockfile pins all transitive dependency versions and npm
    # integrity hashes.
    rm -rf "$srcdir/mpris-vendor"
    mkdir -p "$srcdir/mpris-vendor"

    cp "$srcdir/mpris-package.json" "$srcdir/mpris-vendor/package.json"
    cp "$srcdir/mpris-package-lock.json" "$srcdir/mpris-vendor/package-lock.json"
    cp "$srcdir/mpris-service-${_mpris_ver}.tgz" "$srcdir/mpris-vendor/"

    npm ci \
        --prefix "$srcdir/mpris-vendor" \
        --cache "$srcdir/npm-cache" \
        --omit=dev \
        --no-audit \
        --no-fund \
        --ignore-scripts

    mkdir -p "$srcdir/resources/app/node_modules"
    cp -a "$srcdir/mpris-vendor/node_modules/." "$srcdir/resources/app/node_modules/"
}

prepare() {
    # Extract the Electron app payload from Deezer's Windows installer.
    7z x -so "$pkgname-$pkgver-setup.exe" "\$PLUGINSDIR/app-32.7z" > app-32.7z

    # Extract the app archive so resources/app.asar can be modified.
    7z x -y -bsp0 -bso0 app-32.7z

    # Extract PNG icons from Deezer's Windows .ico file.
    magick resources/win/app.ico resources/win/deezer-%d.png

    # Set up the exact Prettier version used to normalize Deezer's JS/HTML
    # before applying aunetx/deezer-linux patches.
    _setup_prettier

    cd resources/

    # Unpack Electron's asar bundle so we can patch the app contents.
    asar extract app.asar app

    cd "$srcdir/resources/app"
    mkdir -p resources/linux/

    # Generate small tray icons.
    for size in 24 48; do
        magick "$srcdir/resources/win/deezer-8.png" -resize "${size}x${size}" -strip \
            -define png:compression-filter=5 -define png:compression-level=9 \
            "resources/linux/systray-${size}.png"
    done

    # Use the project-specific Prettier config so the generated formatting
    # matches what the upstream patches expect.
    cp "$srcdir/prettierrc.json" .prettierrc
    _prettier --write "build/*.{js,html}"

    # Apply every patch listed in source=().
    local src
    for src in "${source[@]}"; do
        src="${src%%::*}"
        src="${src##*/}"

        [[ $src = *.patch ]] || continue

        echo "Applying patch ${src}..."
        patch --batch --forward --no-backup-if-mismatch -Np1 -l -F0 < "${srcdir}/${src}"
    done

    _setup_mpris

    cd "$srcdir/resources/"

    # Repack the modified Electron app.
    asar pack app app.asar
}

package() {
    mkdir -p "$pkgdir/usr/share/deezer"
    mkdir -p "$pkgdir/usr/share/applications"
    mkdir -p "$pkgdir/usr/bin/"

    for size in 16 22 24 32 48 64 128 256 512; do
        install -d "$pkgdir/usr/share/icons/hicolor/${size}x${size}/apps/"

        magick resources/win/deezer-8.png -resize "${size}x${size}" -strip \
            -define png:compression-filter=5 -define png:compression-level=9 \
            "$pkgdir/usr/share/icons/hicolor/${size}x${size}/apps/deezer-desktop.png"

        chmod 644 "$pkgdir/usr/share/icons/hicolor/${size}x${size}/apps/deezer-desktop.png"
    done

    install -Dm644 resources/app.asar "$pkgdir/usr/share/deezer/app.asar"
    local theme
    for theme in "${source[@]}"; do
        theme="${theme%%::*}"
        [[ $theme = *.css ]] || continue
        install -Dm644 "$srcdir/$theme" \
            "$pkgdir/usr/share/deezer/themes/${theme%-${_patch_commit}.css}.css"
    done
    install -Dm644 "$pkgname-desktop.desktop" "$pkgdir/usr/share/applications/$pkgname-desktop.desktop"
    install -Dm755 deezer-desktop "$pkgdir/usr/bin/deezer-desktop"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
