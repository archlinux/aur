# Maintainer: Gunther Schulz <dev@guntherschulz.de>

pkgname=rclone-bisync-manager-git
pkgver=0.4.0b6.r0.g9fe8212
pkgrel=1
pkgdesc="A daemon-based solution for automated, bidirectional synchronization of files using RClone (window and tray icon included)"
arch=('any')
url="https://github.com/Gunther-Schulz/rclone-bisync-manager"
license=('MIT')
depends=('python' 'rclone' 'python-croniter' 'python-pydantic' 'python-daemon' 'python-yaml' 'python-psutil' 'pyside6' 'qt6-svg' 'qt6-wayland' 'libnotify' 'xdg-utils' 'hicolor-icon-theme')
optdepends=('cpulimit: for limiting CPU usage of rclone processes')
makedepends=('git' 'python-build' 'python-installer' 'python-wheel' 'python-setuptools')
source=("$pkgname::git+$url.git")
sha256sums=('SKIP')
install=rclone-bisync-manager.install

pkgver() {
    cd "$srcdir/$pkgname"
    git describe --long --tags 2>/dev/null | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

# Use system Python so venv in PATH does not break the build (python-build, python-installer from pacman).
build() {
    cd "$srcdir/$pkgname"
    # AUR helpers keep $srcdir between upgrades; a previous version's wheel left in dist/ would
    # also match dist/*.whl in package() and collide with the new one.
    rm -rf dist
    /usr/bin/python -m build --wheel --no-isolation
}

package() {
    cd "$srcdir/$pkgname"
    /usr/bin/python -m installer --destdir="$pkgdir" dist/*.whl

    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"

    # Install user service file
    install -Dm644 systemd/rclone-bisync-manager.service "$pkgdir/usr/lib/systemd/user/rclone-bisync-manager.service"

    # Install sample configuration file
    install -Dm644 examples/config.yaml.example "$pkgdir/usr/share/doc/$pkgname/config.yaml.example"

    # Install tray desktop file and icon (tray is part of main app)
    install -Dm644 desktop/rclone-bisync-manager-tray.desktop "$pkgdir/usr/share/applications/rclone-bisync-manager-tray.desktop"
    install -Dm644 desktop/rclone-bisync-manager.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/rclone-bisync-manager.svg"
}
