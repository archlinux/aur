# Maintainer: Ismet Togay <ismet.togay at gmail dot com>
# Contributor: Christopher Cooper <christopher@cg505.com>

pkgname=cursor-cli
# Upstream versions are YYYY.MM.DD-<commit>. Commits do not sort, so a counter
# is put before them for dates with several releases: YYYY.MM.DD.<n>.<commit>
pkgver=2026.12.29.1.c9d2c23
_pkgver=${pkgver%.*.*}-${pkgver##*.}
pkgrel=1
epoch=1
pkgdesc="Cursor's coding agent for the terminal"
arch=('x86_64' 'aarch64')
url='https://cursor.com/cli'
license=('LicenseRef-Cursor')
depends=(
    'bash'
    'git'
    'libgcc'
    'libstdc++'
)
optdepends=(
    'libsecret: store credentials in the system keyring'
    'wl-clipboard: clipboard support on Wayland'
    'xclip: clipboard support on X11'
    'xdg-utils: open the login page in a browser'
)
options=('!strip' '!debug')
source=('Cursor-TOS') # https://cursor.com/terms-of-service
source_x86_64=("$pkgname-$_pkgver-x86_64.tar.gz::https://downloads.cursor.com/lab/$_pkgver/linux/x64/agent-cli-package.tar.gz")
source_aarch64=("$pkgname-$_pkgver-aarch64.tar.gz::https://downloads.cursor.com/lab/$_pkgver/linux/arm64/agent-cli-package.tar.gz")
# Upstream publishes the SHA-256 of each tarball at <tarball URL>.sha256
sha256sums=('5c851c08bb763ad09ed8d0a14adbe84b7a37411d40ab96c22bb3e6025f37c127')
sha256sums_x86_64=('64a6693919b85003f8af5da9485cd2e6ab1c1ded45f8ba72fa29eee65bebcf56')
sha256sums_aarch64=('6fb4e18801d175ed286fbcaf8fe184f0817ecb9bc39ed621e50eb335be82aa38')

prepare() {
    cd dist-package

    # Turn on upstream's hidden --disable-auto-update option by default. Left
    # off, the CLI downloads its own updates, or replaces itself with Grok
    # Build, in the user's home directory. Fail if the option ever changes.
    local option='"--disable-auto-update","Disable auto-updates").default('
    grep -qF "$option!1)" index.js
    sed -i "s/$option!1)/$option!0)/" index.js
    grep -qF "$option!0)" index.js

    # Only used on macOS (290 MB)
    rm cursor-agent-sea cursor-agent-worker-sea

    # Build leftovers and binaries for other platforms; the modules load
    # build/Release/*.node
    rm -r node_modules/tree-sitter-bash/prebuilds
    rm -r node_modules/tree-sitter{,-bash}/build/Release/obj.target
}

package() {
    install -d "$pkgdir/opt" "$pkgdir/usr/bin"
    cp -a dist-package "$pkgdir/opt/$pkgname"

    # Upstream also links this as "agent", a name other packages already use
    ln -s "/opt/$pkgname/cursor-agent" "$pkgdir/usr/bin/cursor-agent"

    install -Dm644 Cursor-TOS "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
