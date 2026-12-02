# Maintainer: username227 <gfrank227 [at] gmail [dot] com>
pkgname=lhdc4linux
pkgver=0.1.0
pkgrel=1
pkgdesc='Enhanced LHDC v5 Bluetooth audio and bitrate controller for PipeWire'
arch=('x86_64')
url='https://github.com/username227/LHDC4Linux'
license=('GPL-3.0-or-later' 'MIT' 'Apache-2.0')

# The private Bluetooth SPA backend is tied to this exact distro build.
_pwver=1.6.12
_pwpkgver=1:1.6.12-1
# _project_commit=65e5b7b
_encoder_commit=0df76b08196dc26e460404189279b17a7101af74
_donor_commit=7bd4a212127088e80570a125414e474fce58611d

depends=("pipewire=${_pwpkgver}" "pipewire-audio=${_pwpkgver}" "libpipewire=${_pwpkgver}" "pipewire-pulse=${_pwpkgver}" 'wireplumber>=0.5' 'bluez' 'bluez-libs' 'dbus' 'glib2' 'glibc' 'libusb' 'libgcc' 'python' 'libpulse' 'python-gobject' 'gtk3' 'libayatana-appindicator')
makedepends=('git' 'rust' 'meson' 'ninja' 'patchelf' 'pkgconf' 'alsa-lib' 'libdrm' 'ncurses' 'sbc' 'liblc3' 'gettext' 'glib2-devel')
optdepends=('gnome-shell-extension-appindicator: System tray support for GNOME Shell (enable the extension)')
conflicts=('pipewire-bluez5-lhdc-git' 'wireplumber-lhdc-config' 'pipewire-lhdc-meta')
options=('!lto')
source=("LHDC4Linux::git+${url}.git#tag=v${pkgver}"
  "encoder::git+https://github.com/DBeidachazi/liblhdcv5.git#commit=${_encoder_commit}"
  "pipewire-stock::git+https://github.com/PipeWire/pipewire.git#tag=${_pwver}")
sha256sums=('1cbcf996b332db70f2b977b863bc83e14350d5a2099ee6314f5358c9dec6227f'
            '188e84651f80555f2da518e67a4bf98f91615fd1dfe8abec55d937968aa343bf'
            '80b4aa48433e2f40c0219b50f26284084e755f0d7eccc40285b4c5946993594f')
install=lhdc4linux.install

prepare() {
  patch -d "$srcdir/encoder" -Np1 --fuzz=0 -i "$srcdir/LHDC4Linux/patches/encoder-fixed-rates.patch"
  patch -d "$srcdir/pipewire-stock" -Np1 --fuzz=0 -i "$srcdir/LHDC4Linux/patches/pipewire-lhdc.patch"
  cargo fetch --locked --manifest-path "$srcdir/encoder/aosp/Cargo.toml"
}

build() {
  cd "$srcdir/LHDC4Linux"
  CARGO_NET_OFFLINE=true make -C "$srcdir/encoder" PREFIX="$PWD/build/stage" install

  PKG_CONFIG_PATH="$PWD/build/stage/lib/pkgconfig" \
    meson setup build/pipewire "$srcdir/pipewire-stock" \
      --prefix=/usr \
      --libdir=lib \
      --datadir=share \
      --buildtype=plain \
      --wrap-mode=nodownload \
      -Dauto_features=disabled \
      -Dspa-plugins=enabled \
      -Dbluez5=enabled \
      -Ddbus=enabled \
      -Dbluez5-backend-hsp-native=enabled \
      -Dbluez5-backend-hfp-native=enabled \
      -Dbluez5-backend-ofono=enabled \
      -Dbluez5-backend-native-mm=disabled \
      -Dbluez5-backend-hsphfpd=disabled \
      -Dlibusb=enabled \
      -Dbluez5-codec-lc3=enabled \
      '-Dsession-managers=[]' \
      -Dtests=disabled \
      -Dexamples=disabled \
      -Ddocs=disabled \
      -Dman=disabled

  ninja -C build/pipewire \
    spa/plugins/bluez5/libspa-bluez5.so \
    spa/plugins/bluez5/libspa-codec-bluez5-lhdc.so

  meson setup build-package \
    --prefix=/usr --libdir=lib --sysconfdir=/etc \
    --buildtype=plain --wrap-mode=nodownload \
    -Dstock_source="$srcdir/pipewire-stock" \
    -Dbluez_backend=build/pipewire/spa/plugins/bluez5/libspa-bluez5.so \
    -Dlhdc_plugin=build/pipewire/spa/plugins/bluez5/libspa-codec-bluez5-lhdc.so \
    -Dencoder_library=build/stage/lib/liblhdc4linux-encoder.so \
    -Dnative_codec_dir=/usr/lib/spa-0.2/bluez5 \
    -Dinstall_overlay=true -Dvirtual_bluetooth=false
  ninja -C build-package
}

package() {
  cd "$srcdir/LHDC4Linux"
  DESTDIR="$pkgdir" meson install -C build-package --no-rebuild
}
