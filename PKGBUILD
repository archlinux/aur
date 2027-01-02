# Maintainer: Ismet Togay <ismet.togay at gmail dot com>

pkgname=command-code
pkgver=1.100.4
pkgrel=2
pkgdesc='AI coding agent that continuously learns your coding taste'
arch=('x86_64')
url='https://commandcode.ai'
license=('LicenseRef-command-code')
depends=('glibc' 'libgcc' 'nodejs>=22' 'ripgrep')
makedepends=('jq' 'npm')
optdepends=('git: version control integration, worktrees and git-hosted mods'
            'github-cli: pull request reviews with /review'
            'npm: install mods and providers from the npm registry'
            'wl-clipboard: paste from the clipboard on Wayland'
            'xclip: paste from the clipboard on X11')
options=('!debug' '!emptydirs' '!strip')
noextract=("$pkgname-$pkgver.tgz")
source=("$pkgname-$pkgver.tgz::https://registry.npmjs.org/$pkgname/-/$pkgname-$pkgver.tgz"
        'package-lock.json'
        'command-code.sh'
        'LICENSE-command-code')
sha512sums=('0d3e76ba8da76d8939dac78bd5d451229c0b9e5c7780a4f32d363b3f9779bf957749c5e4ff6205e53d2b8b6f65e5cbff51944a1e1ea88b73703b164586fb87d3'
            'e8c41a9cdbb2c89b968d5cf2554d881e6f4a69b4d92610e38bf9dbfc76919267ff37ce09cf18e8c13deab91b75d83deb312cdccc4f3849ed383bfac1563b94ae'
            'fbbea659edbca1951717cec5fb5e3c8d8d3e35893995d3d6b6c8b752b0d17d071d2b68dfa4e328ffb8e4e2ea104ffaee2826d2c71ca9765a9eafa7df9c77f344'
            'd5022cfecb30b276b20517bf0157cc3d40bf0c982ffa75ca06881e43e867076548d8fcd72178dad7b9169ff01f9824964b775f4f0b799e3ff414c91d4797d63d')

# Keep only what is needed at runtime: some devDependencies are private packages that
# npm cannot resolve, and the optional prebuilt ripgrep is replaced by the system one.
# Also used by update.sh, as package-lock.json has to match the result.
_runtime_manifest() {
    jq 'del(.devDependencies, .optionalDependencies, .scripts)' "$1"
}

prepare() {
    # Extracted here, as makepkg would leave files of a previous version in a reused $srcdir
    rm -rf package
    bsdtar -xf "$pkgname-$pkgver.tgz"
    cd package
    _runtime_manifest package.json > package.json.new
    mv package.json.new package.json
    cp "$srcdir/package-lock.json" .
    # The first two options are npm's defaults, set here in case the user's npm config
    # differs: without the optional packages, the native clipboard module is missing
    npm ci --include=optional --install-strategy=hoisted --ignore-scripts \
        --no-audit --no-fund --cache "$srcdir/npm-cache"
}

build() {
    cd package
    # Type declarations and source maps are of no use at runtime
    find node_modules -type f \
        \( -name '*.map' -o -name '*.d.ts' -o -name '*.d.cts' -o -name '*.d.mts' \) -delete
}

check() {
    cd package
    export HOME="$srcdir/home"
    mkdir -p "$HOME"
    [[ "$(COMMANDCODE_SKIP_UPDATES=1 node dist/index.mjs --version)" == "$pkgver" ]]
    # Prebuilt native module, silently ignored by the program if it does not load
    node -e 'require("@crosscopy/clipboard")'
}

package() {
    # Kept out of /usr/lib/node_modules, so that "npm update -g" cannot modify it.
    # The path must still contain node_modules, or the program assumes a development build.
    local _appdir="/usr/lib/$pkgname/node_modules/$pkgname" _name

    install -d "$pkgdir$_appdir"
    # CHANGELOG.md is read at runtime by the /changelog command
    cp -R --preserve=mode,timestamps \
        package/{dist,node_modules,vsix,package.json,CHANGELOG.md} "$pkgdir$_appdir"

    install -Dm755 command-code.sh "$pkgdir/usr/bin/$pkgname"
    for _name in cmd cmdc commandcode; do
        ln -s "$pkgname" "$pkgdir/usr/bin/$_name"
    done

    install -Dm644 package/README.md -t "$pkgdir/usr/share/doc/$pkgname"
    ln -s "$_appdir/CHANGELOG.md" "$pkgdir/usr/share/doc/$pkgname/"
    install -Dm644 LICENSE-command-code "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
