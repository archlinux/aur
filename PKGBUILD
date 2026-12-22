# Maintainer: Mark Wagie <mark dot wagie at proton dot me>
# Contributor: Corey Hinshaw <corey(at)electrickite(dot)org>
pkgname=firmware-manager
_app_id=com.system76.FirmwareManager
pkgver=0.1.5+30+gfe2d580
pkgrel=3
pkgdesc="Generic framework and GTK UI for firmware updates from system76-firmware and fwupd"
arch=('x86_64' 'aarch64')
url="https://github.com/pop-os/firmware-manager"
license=('GPL-3.0-or-later')
depends=(
  'dbus'
  'gtk3'
  'libgcc'
  'openssl'
  'polkit'
  'systemd-libs'
)
makedepends=(
  'cargo'
  'desktop-file-utils'
  'git'
)
checkdepends=('appstream')
optdepends=(
  'fwupd: Generic firmware updates'
  'system76-firmware: System76 firmware updates'
)
conflicts=('libfirmware-manager')
install="$pkgname.install"
_commit=fe2d580fd89b78297e76613c99be3bc659872d98  # branch/master
source=("git+https://github.com/pop-os/firmware-manager.git#commit=${_commit}"
        'add-wheel-to-admin-groups.patch'
        "${_app_id}.policy"
        "$pkgname.sh")
sha256sums=('3263c4b155f6616226bd4beee578e5dcb478ca911ff29ea00be2db02475e85f4'
            '2396af019171b772b8986cebfbd2f805bba42b489023a8a60681b9d2775ece6f'
            '3d268c7f9675af3d7f661f141ee165e4ed5471ba0961bf7755059a423cac5319'
            'fb8395e19bfd54f756dad1d073135c5b41caa2ad27ee0621350fba50b2e7363b')

pkgver() {
  cd "$pkgname"
  git describe --tags --abbrev=7 | sed 's/-/+/g'
}

prepare() {
  cd "$pkgname"

  # https://github.com/pop-os/firmware-manager/pull/164
  patch -Np1 -i ../add-wheel-to-admin-groups.patch

  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target host-tuple
}

build() {
  cd "$pkgname"
  CFLAGS+=" -ffat-lto-objects"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_PROFILE_RELEASE_CODEGEN_UNITS=1
  make prefix=/usr

  # Set Exec & StartupWMClass
  desktop-file-edit \
    --set-key=Exec --set-value="$pkgname" \
    --set-key=StartupWMClass --set-value=Com.system76.FirmwareManager \
    "target/${_app_id}.desktop"
}

check() {
  cd "$pkgname"
  appstreamcli validate --no-net "assets/${_app_id}.appdata.xml"
  desktop-file-validate target/*.desktop
}

package() {
  cd "$pkgname"
  make prefix=/usr DESTDIR="$pkgdir" install

  install -Dm644 "$srcdir/${_app_id}.policy" -t \
    "$pkgdir/usr/share/polkit-1/actions/"

  install -Dm755 "$srcdir/$pkgname.sh" "$pkgdir/usr/bin/$pkgname"
}
