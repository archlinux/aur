# Maintainer: Ismet Togay <ismet.togay at gmail dot com>

pkgname=taste
pkgver=1.0.1
pkgrel=5
pkgdesc='Manage, share and validate the coding preferences learned by Command Code'
arch=('any')
url='https://commandcode.ai'
license=('Apache-2.0 AND MIT')
depends=('command-code' 'nodejs')
checkdepends=('jq' 'semver')
# The program itself, followed by its bundled dependencies (all MIT), except for
# command-code, which is the system package. check() fails if they need an update.
_npm='https://registry.npmjs.org'
source=("$_npm/taste/-/taste-$pkgver.tgz"
        "$_npm/commander/-/commander-14.0.3.tgz"
        "$_npm/find-up/-/find-up-7.0.0.tgz"
        "$_npm/locate-path/-/locate-path-7.2.0.tgz"
        "$_npm/p-limit/-/p-limit-4.0.0.tgz"
        "$_npm/p-locate/-/p-locate-6.0.0.tgz"
        "$_npm/path-exists/-/path-exists-5.0.0.tgz"
        "$_npm/unicorn-magic/-/unicorn-magic-0.1.0.tgz"
        "$_npm/yocto-queue/-/yocto-queue-1.2.2.tgz")
# Every npm tarball unpacks to the same "package" directory: extracted in prepare()
noextract=("${source[@]##*/}")
source+=('taste.sh')
sha512sums=('53a7e86939297e90ca416ab89e32bd073dc2aa606cdb5f2c5853c2a53b4fba5a3c668c79a87b485aa40f4f8067d16ebe2b43a06c022feb6c3b83f68f39ad65c6'
            '1fecb4268fd3d5167da8f3f8121d6991c41c2d1825ada25a48ba323ad1f1bba01aa648d6542cb64a2b75410e31dc39e0f2a0e54ac6447adee0e4fab4e8cbd383'
            '63264cf7d887aea2ca8e6b782c90e3e7c288f9f632b9f44b05261cab27317fffcaa4193d1687b0a065f4e39d26f67078e2aad99e8bf30b6a1e3f985489bc5cfe'
            '82f5628df66f9fb47edaac8f5fc980b8a7051837fa35ceb519dbc669f42c1cbd2c048c5f2b303ebac5a7e06142fdb93e41dc0f503e2458524b844962a6afb454'
            'e5bd11e2dc69ce33d6570fdc5d75117aca03e216fa53fc7d047d3c2fb9f0f86375b1ecc3ccf771791be973d738df77d98416a7ff0bac8db0acab0aa6e0420121'
            'c0faeaeba2e5865effe00182e88f9cab14f4ecb857bd62f4f0b357cf57c434ec34029e2c45967f819a534c9e63a6eaf3cf37d2d96fc67bd058dcb80b8c24a173'
            '46386d7f024ec7370598d3a2ea5b5c6dcbb822ef852f7cc48fcddd9389004be7d5a53c572ced5bdfc46f2604ffd10c2f57f2f7698f53027cafd043aa5b81a831'
            '9517d5abc7c4f20cfa40c06e0cce9af8b3b7200cd38b4e47ea0095694a62af6135470a68e19528838e4aa4d5ca0bf327dd86fd503b87ba67854e8f6257f0fd15'
            'e0b09cb1efd4d8c1d9eb71c025513ebfbd68ef239d21ee1c67bd16a5ff03fc8ca30ca6102d5e460f8e81fa14938c9b2f5793f3b63bc7a14e7cd047edc630d915'
            'b0035d052a3b2bae9e4a6ca11405b59d3e2d7731953eee670bf1420432c891c5cbe8378c740472f8c85f4cc13d4e7a3f644cd0506db765535c13829bdce42893')

# With pkgrel, as leftovers in a reused $srcdir would end up in the package
_app="$pkgname-$pkgver-$pkgrel"

prepare() {
    local _tarball _module

    mkdir -p "$_app"
    bsdtar -xf "${noextract[0]}" --strip-components=1 -C "$_app"
    for _tarball in "${noextract[@]:1}"; do
        _module="$_app/node_modules/${_tarball%-*}"
        mkdir -p "$_module"
        # Type declarations and documentation are of no use at runtime
        bsdtar -xf "$_tarball" --strip-components=1 -C "$_module" \
            --exclude '*.d.ts' --exclude '*.d.mts' --exclude '*.md'
    done

    # Run the packaged command-code directly: upstream goes through npx, which needs npm
    # and may download another copy
    cd "$_app"
    sed -i 's|"npx",\["command-code","taste"|"/usr/bin/command-code",["taste"|' dist/index.mjs
    grep -qF '"/usr/bin/command-code",["taste"' dist/index.mjs
}

check() {
    local _name _range _version

    cd "$_app"
    # Also loads all bundled dependencies
    [[ "$(node dist/index.mjs --version)" == "$pkgver" ]]

    # Bundled versions have to satisfy the ranges that the program and its modules ask for
    while read -r _name _range; do
        _version=$(jq -r .version "node_modules/$_name/package.json")
        echo "$_name $_version (needs $_range)"
        semver -r "$_range" "$_version" > /dev/null
    done < <(jq -r '.dependencies // {} | del(."command-code") | to_entries[] | "\(.key) \(.value)"' \
        package.json node_modules/*/package.json)
}

package() {
    local _appdir="$pkgdir/usr/lib/$pkgname" _module

    install -Dm755 taste.sh "$pkgdir/usr/bin/$pkgname"

    # Kept out of /usr/lib/node_modules, so that "npm update -g" cannot modify it
    cd "$_app"
    install -d "$_appdir"
    cp -R --preserve=mode,timestamps dist node_modules package.json "$_appdir"

    install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname"
    for _module in node_modules/*; do
        install -Dm644 "$_module"/[Ll][Ii][Cc][Ee][Nn][Ss][Ee] \
            "$pkgdir/usr/share/licenses/$pkgname/LICENSE.${_module##*/}"
    done
}
