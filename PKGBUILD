# Maintainer: Martin Kopecký <kopecky@thekrew.app>
pkgname=spot-bin
pkgver=0.14.2
pkgrel=1
pkgdesc='TOML+CSS dialog runtime for Wayland (layer-shell overlays), prebuilt binary'
arch=('x86_64')
url='https://github.com/KopyTKG/spot'
license=('MIT')
depends=('glibc' 'gtk4' 'gtk4-layer-shell')
optdepends=('wl-clipboard: submit.copy')
provides=('spot')
conflicts=('spot' 'spot-git')

_release="$url/releases/download/v$pkgver"
# The tagged source archive supplies LICENSE, README.md and examples/.
source=("spot-linux-x64-$pkgver::$_release/spot-linux-x64"
        "spot-mod-host-linux-x64-$pkgver::$_release/spot-mod-host-linux-x64"
        "spot-approve-linux-x64-$pkgver::$_release/spot-approve-linux-x64"
        "spot-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
noextract=("spot-linux-x64-$pkgver" "spot-mod-host-linux-x64-$pkgver" "spot-approve-linux-x64-$pkgver")
sha256sums=('d3173fec19de0d6aedd27f1ef707aa069b563216d2982e5f840d28e4109149ef'
            'a5886b437bccdf1ecb1449361073989c1b7cfe3e4d96f7d9a85a2b959d41be82'
            '607e4e8e206b000d626d10cbb84e554a31646e4f57db8f9aeb679988e2c771af'
            'e0d1eba828d8c81a07b26a5e3704ae2be1af57b0f26c7b19a2faa3eb7f261a48')

package() {
  install -Dm755 "$srcdir/spot-linux-x64-$pkgver" "$pkgdir/usr/bin/spot"
  # Beside spot, where it looks for it; runs mods in their sandbox.
  install -Dm755 "$srcdir/spot-mod-host-linux-x64-$pkgver" "$pkgdir/usr/bin/spot-mod-host"
  # Runs as root, through your own /etc/spot/escalate: where spot looks for it.
  install -Dm755 "$srcdir/spot-approve-linux-x64-$pkgver" "$pkgdir/usr/lib/spot/spot-approve"
  # The password popup of root commands: spot itself, by the name sudo -A
  # runs it as from the escalator (SUDO_ASKPASS, fixed in the script).
  ln -s /usr/bin/spot "$pkgdir/usr/lib/spot/spot-askpass"
  cd "$srcdir/spot-$pkgver"
  # The launcher's ready-made sources (docs/launcher.md#recipes): configs name them
  # by this path, so they work without being copied onto the PATH.
  [ ! -d examples/sources ] || install -Dm755 -t "$pkgdir/usr/lib/spot/sources" examples/sources/*.sh
  # An example only: installing an escalator is your own act.
  install -Dm755 packaging/escalate.example "$pkgdir/usr/share/spot/escalate.example"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/spot/README.md"
  # examples/ has a demo/ subdirectory, which `install -t ... examples/*` would refuse
  cp -r examples "$pkgdir/usr/share/doc/spot/"
  [ ! -d docs ] || cp -r docs "$pkgdir/usr/share/doc/spot/"   # absent before v0.2.1
  [ ! -d schema ] || { install -d "$pkgdir/usr/share/spot" && cp -r schema "$pkgdir/usr/share/spot/"; }
  [ ! -f packaging/systemd/spot.service ] ||   # absent before v0.4.1
    install -Dm644 packaging/systemd/spot.service "$pkgdir/usr/lib/systemd/user/spot.service"
}
