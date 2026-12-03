# Maintainer: Joshua Williams <jjoshau@pm.me>
#
# Upstream's prebuilt PyInstaller bundle of the CamillaDSP web GUI backend
# (camillagui-backend + frontend). It bundles its own Python and libraries.
#
# Differences from upstream's Raspberry-Pi layout (/opt, ~/camilladsp): the
# bundle lives in /usr/lib/camillagui, settings in /etc/camillagui (backup
# files, passed via --config), and a systemd *user* unit is shipped. The
# backend listens on 127.0.0.1 by default (no authentication) -- see
# README.md for exposing it.
#
# To bump: change pkgver, run `updpkgsums`, regenerate .SRCINFO. Also check
# that camilladsp-bin's pinned version is one this release supports.
#
pkgname=camillagui-bin
pkgver=4.1.0
pkgrel=1
pkgdesc="Web interface for CamillaDSP (prebuilt backend bundle, systemd user service)"
arch=('x86_64' 'aarch64')
url="https://github.com/HEnquist/camillagui-backend"
license=('GPL-3.0-only')
depends=('camilladsp' 'glibc')
provides=("camillagui=$pkgver" "camillagui-backend=$pkgver")
conflicts=('camillagui' 'camillagui-backend')
backup=('etc/camillagui/camillagui.yml'
        'etc/camillagui/gui-config.yml')
# PyInstaller bundle: stripping corrupts the embedded archive.
# (namcap reports an "insecure RUNPATH" of /opt/hostedtoolcache/... in the
# bundled Python libs; that is upstream's CI path, absent on a real system and
# root-owned under /opt, and PyInstaller sets LD_LIBRARY_PATH itself.)
options=(!strip !debug)
install="$pkgname.install"

_rel="$url/releases/download/v$pkgver"
source=("camillagui.service"
        "camillagui.yml"
        "README.md"
        "upstream-LICENSE-$pkgver.txt::https://raw.githubusercontent.com/HEnquist/camillagui-backend/v$pkgver/LICENSE.txt")
source_x86_64=("camillagui-$pkgver-x86_64.tar.gz::$_rel/bundle_linux_amd64.tar.gz")
source_aarch64=("camillagui-$pkgver-aarch64.tar.gz::$_rel/bundle_linux_aarch64.tar.gz")
sha256sums=('54b8eb978f1e92e875834e7aefb055df086451d1d0ebe4a6e35387efaa5539b8'
            '31bc6abd8d8f808cf192197cf7c6fd03154c17ff7f3e27a2928c1e85b47b65ef'
            '6fd0ccfaa93b91b3cfdc961e4b1c13178ebb652190854690b89536cf3cf7fdc1'
            '3972dc9744f6499f0f9b2dbf76696f2ae7ad8af9b23dde66d6af86c9dfb36986')
sha256sums_x86_64=('86fd3cde575038f312ede7bad0910dc5e46b974cafc048c26115ec3cb9f54792')
sha256sums_aarch64=('9a5415b44dda58478f18de9fd572edf092f659fd5e45cbe8086ff5648dc089d7')
noextract=("camillagui-$pkgver-x86_64.tar.gz" "camillagui-$pkgver-aarch64.tar.gz")

prepare() {
    mkdir -p "$srcdir/bundle"
    bsdtar -xf "$srcdir/camillagui-$pkgver-$CARCH.tar.gz" -C "$srcdir/bundle"
}

package() {
    install -dm755 "$pkgdir/usr/lib"
    cp -a "$srcdir/bundle/camillagui_backend" "$pkgdir/usr/lib/camillagui"
    # The tarball is owned by the upstream builder; normalise.
    chown -R root:root "$pkgdir/usr/lib/camillagui" 2>/dev/null || true
    install -dm755 "$pkgdir/usr/bin"
    ln -s ../lib/camillagui/camillagui_backend "$pkgdir/usr/bin/camillagui-backend"

    # Settings: our own camillagui.yml (localhost, XDG paths); upstream's
    # gui-config.yml unchanged.
    install -Dm644 camillagui.yml -t "$pkgdir/etc/camillagui"
    install -Dm644 "$pkgdir/usr/lib/camillagui/_internal/config/gui-config.yml" \
        "$pkgdir/etc/camillagui/gui-config.yml"

    install -Dm644 camillagui.service -t "$pkgdir/usr/lib/systemd/user"
    install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
    install -Dm644 "upstream-LICENSE-$pkgver.txt" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
