# Maintainer: dougEfresh <dchimento@gmail.com>
pkgname=pi-coding-agent-git
_pkgname=pi-coding-agent
pkgver=1.8.0.r613.g0c09d43a72
pkgrel=1
pkgdesc="Coding agent CLI with read, bash, edit, write tools and session management"
url="https://github.com/earendil-works/pi"
arch=('x86_64' 'aarch64')
license=('MIT')
depends=('nodejs>=22.19.0' 'libxcb')
makedepends=('git' 'npm')
optdepends=(
    'fd: fast file discovery for built-in find tool'
    'ripgrep: fast content search for built-in grep tool'
    'wl-clipboard: Wayland clipboard support'
    'xclip: X11 clipboard write and fallback support'
    'xsel: alternative X11 clipboard support'
)
provides=('pi-coding-agent')
conflicts=('pi-coding-agent')
install=pi-coding-agent-git.install
options=('!strip' '!debug')
source=(
    "${_pkgname}::git+https://github.com/earendil-works/pi"
    'pi-wrapper'
    'APPEND_SYSTEM.md.example'
)
sha256sums=('SKIP'
            '0bede6d4028640ed17e0db4a83acc8b0c37fb46880ef3402bee0614f809d095c'
            '330d27cee1e0723113767a9e7b881da2edccddb0215cfc96f74186d367452211')

pkgver() {
    cd "$srcdir/$_pkgname"
    git describe --long --tags --match 'v[0-9]*' | sed 's/^v//;s/-/.r/;s/-/./'
}

build() {
    cd "$srcdir/$_pkgname"
    npm ci --ignore-scripts --no-audit --no-fund
    npm run build:native:linux
    npm run pack:packages -- --out "$srcdir/artifacts" --force

    local _stage="$srcdir/$_pkgname-install"
    install -d "$_stage"
    cp packages/coding-agent/install-lock/package.json "$_stage/package.json"
    cp packages/coding-agent/install-lock/package-lock.json "$_stage/package-lock.json"

    node scripts/use-local-packages.mjs \
        --manifest "$srcdir/artifacts/manifest.json" \
        --consumer "$_stage" \
        --package @earendil-works/pi-coding-agent

    (
        cd "$_stage"
        npm install --omit=dev --ignore-scripts --no-audit --no-fund
    )
}

check() {
    local _stage="$srcdir/$_pkgname-install"
    local _pkgdir="$_stage/node_modules/@earendil-works/pi-coding-agent"
    local _expected_ver
    _expected_ver=$(node -p "require('$_pkgdir/package.json').version")

    local _actual_ver
    _actual_ver=$(PI_OFFLINE=1 node "$_pkgdir/dist/bundle/cli.js" --version)
    test "$_actual_ver" = "$_expected_ver"

    node -e "
        const fs = require('node:fs');
        const path = require('node:path');
        const dir = path.join(process.argv[1], 'node_modules/@earendil-works/pi-tui/native/linux/prebuilds/linux-' + process.arch);
        for (const file of fs.readdirSync(dir)) {
            if (file.endsWith('.node')) require(path.join(dir, file));
        }
        require(path.join(process.argv[1], 'node_modules/@silvia-odwyer/photon-node'));
        require.resolve('quickjs-wasi/quickjs.wasm', { paths: [process.argv[1]] });
    " "$_stage"
}

package() {
    install -Dm755 "$srcdir/pi-wrapper" "$pkgdir/usr/bin/pi"

    local _destdir="$pkgdir/usr/lib/$_pkgname"
    install -d "$_destdir"
    cp -a "$srcdir/$_pkgname-install/node_modules" "$_destdir/"
    rm -f "$_destdir/node_modules/.package-lock.json"

    local _node_arch
    _node_arch=$(node -p 'process.arch')
    local _tui_native="$_destdir/node_modules/@earendil-works/pi-tui/native"
    find "$_tui_native" -mindepth 1 -maxdepth 1 \( -name darwin -o -name win32 \) -exec rm -r {} +
    find "$_tui_native/linux/prebuilds" -mindepth 1 -maxdepth 1 ! -name "linux-$_node_arch" -exec rm -r {} +

    local _pkgroot="$_destdir/node_modules/@earendil-works/pi-coding-agent"
    install -Dm644 "$_pkgroot/README.md" "$pkgdir/usr/share/doc/$_pkgname/README.md"
    install -Dm644 "$srcdir/APPEND_SYSTEM.md.example" "$pkgdir/usr/share/doc/$_pkgname/APPEND_SYSTEM.md.example"
    install -Dm644 "$srcdir/$_pkgname/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
