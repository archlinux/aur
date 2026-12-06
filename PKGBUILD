# Maintainer: wolfyrion <7496388+wolfyrion@users.noreply.github.com>
# Wolf CE as released: the release's Arch Linux package, built on current
# Arch by the release workflow and checked there. Made from packaging/aur in
# the Wolf CE source by tools/aur-update.sh.
pkgname=wolf-ce-bin
_pkgname=wolf-ce
pkgver=2.2.16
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
# WOLFCE_RELEASE_FILE: a local copy of the release's package, for a test.
source=("${WOLFCE_RELEASE_FILE:-https://github.com/wolfyrion/Wolf-CE/releases/download/v$pkgver/$_file}"
        'wolf-ce-ptrace' 'wolf-ce-ptrace-save.hook' 'wolf-ce-ptrace-restore.hook')
noextract=("$_file")
sha256sums=('f3e9d3478850153b6e7796c1980deebcc36d9efeb595ec987ca34341327dda61'
            'd020b3af2d9e20612a62f7fa4d137cd8e81df8d62e913a4659de9cc90f7291de' 'f6718491a1e72b6aadd54591cf3f563a513c646bc48c4f604e63a4c034274323' '2152f5fd8d7789cac4153fddad4ae077f3931fa61f911360fa51469fb176c6f5')

package() {
    bsdtar -xf "$srcdir/$_file" -C "$pkgdir" --exclude '.PKGINFO' --exclude '.MTREE' --exclude '.BUILDINFO' --exclude '.INSTALL'
    # An update keeps the ptrace capability the user gave the programs.
    install -Dm755 wolf-ce-ptrace "$pkgdir/usr/share/libalpm/scripts/wolf-ce-ptrace"
    install -Dm644 -t "$pkgdir/usr/share/libalpm/hooks" wolf-ce-ptrace-save.hook wolf-ce-ptrace-restore.hook
}
