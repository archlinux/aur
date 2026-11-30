# Maintainer: Mikalai Barysevich <nick.barysevich@gmail.com>
pkgname=cleverswitch
pkgver=2.2.13
pkgrel=1
pkgdesc="Synchronize Logitech Easy-Switch host switching between keyboard and mouse"
arch=('any')
url="https://github.com/MikalaiBarysevich/CleverSwitch"
license=('GPL-3.0-or-later')
# python-jeepney carries the session bus edge switch uses on KDE and GNOME; libinput is loaded with ctypes for
# Hyprland and KDE, so the dependency cannot be discovered from the wheel metadata.
depends=('python' 'python-yaml' 'hidapi' 'python-jeepney' 'libinput')
makedepends=('python-build' 'python-installer' 'python-wheel' 'python-setuptools' 'python-setuptools-scm')
install="$pkgname.install"
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
        "cleverswitch.service")
sha256sums=('08301388f1fd97251a88207e4f6d5abf2803072d06f8a788d3011400f7a14529'
            '978f0bab35fd9289202571036e881ae52975c74a0178489d6686d005dd6d712a')

build() {
    cd "CleverSwitch-$pkgver"
    export SETUPTOOLS_SCM_PRETEND_VERSION_FOR_CLEVERSWITCH="$pkgver"
    python -m build --wheel --no-isolation
}

package() {
    cd "CleverSwitch-$pkgver"

    # Python package + `cleverswitch` entry point
    python -m installer --destdir="$pkgdir" dist/*.whl

    # udev rule — vendor dir so pacman fully owns its lifecycle. It grants hidraw access for HID++ and, in its
    # second part, /dev/input access for edge switch on Hyprland and KDE Plasma (see the Edge Switch section of README.md).
    install -Dm644 rules.d/42-cleverswitch.rules \
        "$pkgdir/usr/lib/udev/rules.d/42-cleverswitch.rules"

    # Opt-in autostart: `systemctl --user enable --now cleverswitch.service`
    install -Dm644 "$srcdir/cleverswitch.service" \
        "$pkgdir/usr/lib/systemd/user/cleverswitch.service"

    # GNOME Shell extension, for edge switch on GNOME; the user enables it once. Conditional because tarballs
    # older than the release that added it have no gnome-extension/.
    if [ -d gnome-extension/cleverswitch@mikalaibarysevich.github.io ]; then
        install -d "$pkgdir/usr/share/gnome-shell/extensions"
        cp -r gnome-extension/cleverswitch@mikalaibarysevich.github.io \
            "$pkgdir/usr/share/gnome-shell/extensions/"
    fi

    # Docs and the example config, so `man`-less users can read the guides offline
    install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
    if [ -d docs ]; then
        cp -r docs "$pkgdir/usr/share/doc/$pkgname/docs"
    fi
    install -Dm644 config.example.yaml "$pkgdir/usr/share/doc/$pkgname/config.example.yaml"

    # License
    install -Dm644 LICENSE.txt "$pkgdir/usr/share/licenses/$pkgname/LICENSE.txt"
}
