# Maintainer: Fermín Olaiz <fermin@olaiz.net>

pkgname=plasma-taskbar-sync-git
pkgver=r3.12bcb31
pkgrel=1
pkgdesc='Keep pinned apps and their order in sync across KDE Plasma taskbars'
arch=('any')
url='https://github.com/SleepyStew/plasma-taskbar-sync'
license=('MPL-2.0')
depends=('python' 'qt6-tools' 'kservice')
makedepends=('git')
provides=('plasma-taskbar-sync')
conflicts=('plasma-taskbar-sync')
install="$pkgname.install"
source=("$pkgname::git+$url"
    10-hardening.conf
    launcher.py)
sha256sums=('SKIP'
            'bc5795a82aedb4aea88bdbff994784d9443669393d1a36c5d9cf8036f51245a2'
            '4f7993fb72e01307b61eda136dbb1d65b6d0ac483c203029fa66bb1548a89491')

pkgver() {
    cd "$pkgname"
    printf 'r%s.%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

prepare() {
    cd "$pkgname"
    sed -i 's#^ExecStart=%h/\.local/bin/plasma-taskbar-sync #ExecStart=/usr/bin/plasma-taskbar-sync #' \
        systemd/plasma-taskbar-sync.service
    grep -qx 'ExecStart=/usr/bin/plasma-taskbar-sync watch' \
        systemd/plasma-taskbar-sync.service
}

check() {
    cd "$pkgname"
    PYTHONPATH=src PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests -v
}

package() {
    cd "$pkgname"

    local site
    site=$(python -c 'import sysconfig; print(sysconfig.get_path("purelib"))')

    # py module and launcher
    install -Dm644 -t "$pkgdir$site/plasma_taskbar_sync" src/plasma_taskbar_sync/*.py
    install -Dm755 "$srcdir/launcher.py" "$pkgdir/usr/bin/plasma-taskbar-sync"
    install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE

    # systemd user service
    install -Dm644 -t "$pkgdir/usr/lib/systemd/user" systemd/plasma-taskbar-sync.service
    install -Dm644 -t "$pkgdir/usr/lib/systemd/user/plasma-taskbar-sync.service.d" "$srcdir/10-hardening.conf"
}
