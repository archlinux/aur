# Maintainer: wolfyrion <7496388+wolfyrion@users.noreply.github.com>
# Wolf CE as released: the release's Arch Linux package, built on current
# Arch by the release workflow and checked there. Made from packaging/aur in
# the Wolf CE source by tools/aur-update.sh.
pkgname=wolf-ce-bin
_pkgname=wolf-ce
pkgver=2.2.18
pkgrel=1
pkgdesc="Memory scanner, debugger and trainer for Linux, Wine, Proton and Steam games; opens Cheat Engine tables (release build)"
arch=('x86_64')
url="https://github.com/wolfyrion/Wolf-CE"
license=('MIT')
depends=('qt6-base' 'capstone' 'elfutils' 'openssl' 'zlib' 'hicolor-icon-theme' 'libcap')
optdepends=('soundtouch: pitch-corrected audio under the speedhack'
            'mono: Mono/Unity dissector for native Mono games'
            'sqlite: the SQL objects of Lua scripts (createSQLite3Connection)'
            'qt6-wayland: native Wayland windows')
provides=('wolf-ce' 'wolfce')
conflicts=('wolf-ce' 'wolfce')
install=wolf-ce.install
# The release's files as published (the trainer runner is checked byte for byte).
options=('!debug' '!strip')
_file="$_pkgname-$pkgver-1-x86_64.pkg.tar.zst"
# WOLFCE_RELEASE_FILE: a local copy of the release's package, for a test
# (its .sha256 and .sha256.sig beside it).
_release="${WOLFCE_RELEASE_FILE:-https://github.com/wolfyrion/Wolf-CE/releases/download/v$pkgver/$_file}"
# The signature is saved under another name: makepkg takes a .sig for a
# PGP signature.
source=("$_release" "$_release.sha256" "$_file.sha256.ed25519::$_release.sha256.sig"
        'wolf-ce-ptrace' 'wolf-ce-ptrace-save.hook' 'wolf-ce-ptrace-restore.hook')
noextract=("$_file")
# The package's checksum is the release's; its checksum file must also carry
# the publisher's signature (prepare), by one of the keys of
# packaging/release-key.pub in the Wolf CE source.
sha256sums=('c9cf79a5a9717170e02d01d8cfe5375bdc9d2cfbe16503265c1c29f300d8ca92' 'SKIP' 'SKIP'
            'd020b3af2d9e20612a62f7fa4d137cd8e81df8d62e913a4659de9cc90f7291de' 'f6718491a1e72b6aadd54591cf3f563a513c646bc48c4f604e63a4c034274323' '2152f5fd8d7789cac4153fddad4ae077f3931fa61f911360fa51469fb176c6f5')
_releasekeys=('8b8ca8922cde5f4788e813b31f5bcdafab84c4277c32e68c95531c37483b228b')

prepare() {
    # The signed bytes are "wolfce-release 1", a line feed and the checksum
    # file; the signature is Ed25519 in hex, the keys are raw Ed25519 public
    # keys in hex (the same check as Wolf CE's updater).
    local key signed=0
    { printf 'wolfce-release 1\n'; cat "$_file.sha256"; } > release-signed
    tr -d ' \n' < "$_file.sha256.ed25519" | tr 'a-f' 'A-F' | basenc --base16 -d > release.sig
    for key in "${_releasekeys[@]}"; do
        printf '302A300506032B6570032100%s' "${key^^}" | basenc --base16 -d |
            openssl pkey -pubin -inform DER -out release-key.pem 2>/dev/null || continue
        if openssl pkeyutl -verify -pubin -inkey release-key.pem -rawin -in release-signed \
                -sigfile release.sig >/dev/null 2>&1; then signed=1; break; fi
    done
    if [ "$signed" != 1 ]; then
        error "$_file.sha256 does not carry the Wolf CE publisher's signature"
        return 1
    fi
    local sum name
    read -r sum name < "$_file.sha256"
    if [ "${name#\*}" != "$_file" ] || [ "$sum" != "$(sha256sum "$_file" | cut -c1-64)" ]; then
        error "$_file is not the file its signed checksum names"
        return 1
    fi
}
package() {
    bsdtar -xf "$srcdir/$_file" -C "$pkgdir" --exclude '.PKGINFO' --exclude '.MTREE' --exclude '.BUILDINFO' --exclude '.INSTALL'
    # An update keeps the ptrace capability the user gave the programs.
    install -Dm755 wolf-ce-ptrace "$pkgdir/usr/share/libalpm/scripts/wolf-ce-ptrace"
    install -Dm644 -t "$pkgdir/usr/share/libalpm/hooks" wolf-ce-ptrace-save.hook wolf-ce-ptrace-restore.hook
}
