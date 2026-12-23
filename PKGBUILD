# Maintainer: Papa Gaye <papagaye744@gmail.com>

pkgname=cabin-browser
pkgver=0.19.3
pkgrel=1
_electron_major=44
pkgdesc="Open-source, local-first fingerprint browser for isolated profiles and AI-assisted workflows"
arch=('x86_64')
url="https://github.com/OliverWalker1122/Cabin"
license=('AGPL-3.0-only')
depends=(
    "electron${_electron_major}"
    'gtk3'
    'libnotify'
    'nss'
    'libxss'
    'libxtst'
    'xdg-utils'
    'at-spi2-core'
    'util-linux-libs'
    'libsecret'
)
makedepends=('nodejs' 'npm')
optdepends=('libappindicator-gtk3: system tray icon support')
conflicts=('cabin-browser-bin')
options=('!strip')
source=("cabin-browser-${pkgver}.tar.gz::https://github.com/OliverWalker1122/Cabin/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('6e566a6fe076d78ba5781b15d6a528012b6e21f4ec835c9cfc5d2591b3adbc48')

build() {
    cd "Cabin-${pkgver}"

    unset NODE_ENV
    export ELECTRON_SKIP_BINARY_DOWNLOAD=1
    export npm_config_cache="${srcdir}/npm-cache"

    npm ci --include=dev --ignore-scripts --no-audit --no-fund
    npm run build

    # These renderer dependencies are bundled into dist/renderer by Vite and
    # are not needed at runtime. Remove them before pruning so they are not
    # shipped in the installed node_modules tree.
    cp package.json package.json.orig
    node -e '
        const fs = require("node:fs");
        const pkg = JSON.parse(fs.readFileSync("package.json", "utf8"));
        for (const name of [
            "@fluentui/react-components",
            "@fluentui/react-icons",
            "dayjs",
            "react",
            "react-dom",
        ]) {
            delete pkg.dependencies?.[name];
        }
        fs.writeFileSync("package.json", JSON.stringify(pkg, null, 4));
    '
    npm prune --omit=dev --ignore-scripts --no-audit --no-fund
    mv package.json.orig package.json
}

package() {
    cd "Cabin-${pkgver}"

    install -dm755 "${pkgdir}/usr/lib/${pkgname}/assets"
    cp -a dist package.json node_modules "${pkgdir}/usr/lib/${pkgname}/"
    install -m644 assets/icon.png "${pkgdir}/usr/lib/${pkgname}/assets/icon.png"
    install -dm755 "${pkgdir}/usr/lib/${pkgname}/resources/sing-box"
    install -Dm644 scripts/mcp-stdio.mjs "${pkgdir}/usr/lib/${pkgname}/scripts/mcp-stdio.mjs"
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"

    install -dm755 "${pkgdir}/usr/bin"
    cat > "${pkgdir}/usr/bin/cabin-browser" <<EOF
#!/bin/sh
exec /usr/bin/electron${_electron_major} /usr/lib/${pkgname} "\$@"
EOF
    chmod 755 "${pkgdir}/usr/bin/cabin-browser"

    install -Dm644 assets/icon.png "${pkgdir}/usr/share/icons/hicolor/512x512/apps/${pkgname}.png"

    install -dm755 "${pkgdir}/usr/share/applications"
    cat > "${pkgdir}/usr/share/applications/${pkgname}.desktop" <<'EOF'
[Desktop Entry]
Name=Cabin
Comment=Open-source, local-first fingerprint browser for isolated profiles and AI-assisted workflows
Exec=/usr/bin/cabin-browser %U
Icon=cabin-browser
Terminal=false
Type=Application
Categories=Utility;Network;
StartupWMClass=Cabin
EOF
}
