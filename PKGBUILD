# Maintainer: Nasir A. <112448715+NasirA1991@users.noreply.github.com>
# Retired upstream. Choose platinumspoon-bin or platinumspoon-beta-bin.
pkgname=platinumspoon-git
pkgver=1.8.1
pkgrel=2
pkgdesc="Retired development package. Switch to platinumspoon-bin (stable) or platinumspoon-beta-bin (preview)."
arch=('any')
url="https://github.com/NasirA1991/PlatinumSpoon"
license=('GPL-3.0-only')
depends=('python' 'python-pyqt6' 'python-cryptography' 'python-websockets'
         'python-nodriver' 'python-curl-cffi-git' 'hicolor-icon-theme')
optdepends=('chromium: browser for CAPTCHA-protected hosts'
            'brave-bin: alternative browser for CAPTCHA-protected hosts'
            '7zip: auto-extraction of downloaded archives')
makedepends=('git')
checkdepends=('7zip')
provides=('platinumspoon')
conflicts=('platinumspoon-bin' 'platinumspoon')
source=("$pkgname::git+$url.git")
# VCS package: the source moves with main. A fixed tarball checksum would stop
# it being a -git package; install platinumspoon-bin for a pinned release.
sha256sums=('SKIP')

pkgver() {
    cd "$srcdir/$pkgname"
    local base
    base=$(git describe --tags --abbrev=0 2>/dev/null | sed 's/^v//') || base=1.8.1
    printf '%s.r%s.g%s' "${base:-1.8.1}" \
        "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

check() {
    cd "$srcdir/$pkgname"
    for t in test_*.py; do
        python "$t"
    done
}

package() {
    cd "$srcdir/$pkgname"
    local _dir="$pkgdir/usr/share/platinumspoon"
    install -Dm0644 -t "$_dir" $(ls *.py | grep -v '^test_') \
        PlatinumSpoon.png PlatinumSpoon.ico
    # The provider core package must be installed beside the root modules
    # (providers.py imports host_providers statically).
    install -Dm0644 -t "$_dir/host_providers" host_providers/*.py
    install -Dm0644 -t "$_dir/theme_assets" theme_assets/*
    python -m compileall -q -s "$pkgdir" -p / "$_dir"

    install -dm0755 "$pkgdir/usr/bin"
    printf '#!/bin/sh\nexec python /usr/share/platinumspoon/platinumspoon.py "$@"\n' \
        > "$pkgdir/usr/bin/platinumspoon"
    chmod 0755 "$pkgdir/usr/bin/platinumspoon"

    install -Dm0644 packaging/linux/io.github.NasirA1991.PlatinumSpoon.desktop \
        "$pkgdir/usr/share/applications/io.github.NasirA1991.PlatinumSpoon.desktop"
    install -Dm644 packaging/linux/io.github.NasirA1991.PlatinumSpoon.png \
        "$pkgdir/usr/share/icons/hicolor/512x512/apps/io.github.NasirA1991.PlatinumSpoon.png"
    install -Dm644 packaging/linux/io.github.NasirA1991.PlatinumSpoon.metainfo.xml \
        "$pkgdir/usr/share/metainfo/io.github.NasirA1991.PlatinumSpoon.metainfo.xml"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/platinumspoon/LICENSE"
}
