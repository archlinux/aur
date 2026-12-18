# Maintainer: Mateusz Kiersnowski <mateusz.kiersnowski@gmail.com>
# Contributor: Nicolas Stalder <n+archlinux@stalder.io>
pkgname=yubihsm2-sdk
pkgver=2026.04
pkgrel=1
_fedora=43
_connector=3.0.7
_manager=1.0.0
_setup=2.3.4
_shell=2.7.3
pkgdesc="YubiHSM2 SDK"
url="https://developers.yubico.com/YubiHSM2/Releases/"
arch=(x86_64)
license=(Apache-2.0 "custom:https://www.yubico.com/support/terms-conditions/yubico-license-agreement/")
# the prebuilt binaries link against OpenSSL 3 (libcrypto.so.3, libssl.so.3)
depends=(curl gcc-libs glibc libedit libusb openssl-3 pcsclite zlib)
provides=("libyubihsm=$_shell" "libykhsmauth=$_shell" "yubihsm-shell=$_shell"
          "yubihsm-auth=$_shell" "yubihsm-wrap=$_shell" "yubihsm-pkcs11=$_shell"
          "yubihsm-connector=$_connector"
          "yubihsm-manager=$_manager")
conflicts=(libyubihsm libykhsmauth yubihsm-shell yubihsm-auth yubihsm-wrap yubihsm-pkcs11
           yubihsm-connector yubihsm-manager)
backup=(etc/yubihsm-connector.yaml)
options=(!strip !debug)
source=(
	"https://developers.yubico.com/YubiHSM2/Releases/$pkgname-${pkgver/./-}-fedora$_fedora-amd64.tar.gz"
	"70-yubihsm2.rules"
	"yubihsm-connector.service"
	"yubihsm-connector.yaml"
)
sha256sums=('0d265ac321e2296687d59b00506116191070ddcbc8c23ed15b50bca9ea10599a'
            'ecd8ad2475463759ae8aa261542856f7f00428a7759252c4b435f5e6775d5cd0'
            '3f2e731277d0fbdda8fe7fbff1e04eaf8d2ea40e5ea2b8db7d882f4a5af463b2'
            '6f5415db4913d31c0bc6dc398f89e93308251a6f86d07354dc16f062b8e726e0')

prepare() {
  cd "$srcdir"

  local _rpm
  for _rpm in "connector-$_connector" "devel-$_shell" "manager-$_manager" \
              "setup-$_setup" "shell-$_shell"; do
    mkdir -p "yubihsm-${_rpm%-*}"
    bsdtar -xf "yubihsm2-sdk/yubihsm-$_rpm-1.fc$_fedora.x86_64.rpm" -C "yubihsm-${_rpm%-*}"
  done

  # the shipped .pc files point at Yubico's build directory
  sed -i -e 's|^libdir=.*|libdir=/usr/lib|' \
         -e 's|^includedir=.*|includedir=/usr/include|' \
         -e 's|^Libs: ${libdir}|Libs: -L${libdir}|' \
         -e 's|^Cflags: ${includedir}|Cflags: -I${includedir}|' \
         yubihsm-devel/usr/lib64/pkgconfig/*.pc
}

package() {
  cd "$srcdir"

  # executables
  install -Dm755 -t "$pkgdir/usr/bin" yubihsm-{connector,manager,setup,shell}/usr/bin/*

  # headers
  install -Dm644 -t "$pkgdir/usr/include" yubihsm-devel/usr/include/*.h
  install -Dm644 -t "$pkgdir/usr/include/pkcs11" yubihsm-devel/usr/include/pkcs11/*.h

  # libraries
  install -Dm755 -t "$pkgdir/usr/lib" yubihsm-shell/usr/lib64/*.so."$_shell"
  cp -d yubihsm-shell/usr/lib64/*.so.2 yubihsm-devel/usr/lib64/*.so "$pkgdir/usr/lib"
  install -Dm755 -t "$pkgdir/usr/lib/pkcs11" yubihsm-shell/usr/lib64/pkcs11/yubihsm_pkcs11.so
  install -Dm644 -t "$pkgdir/usr/lib/pkgconfig" yubihsm-devel/usr/lib64/pkgconfig/*.pc

  # licenses
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname/yubihsm-connector" \
    yubihsm-connector/usr/share/licenses/yubihsm-connector/LICENSE
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname/yubihsm-shell" \
    yubihsm-shell/usr/share/licenses/yubihsm-shell/LICENSE
  cp -r --no-preserve=mode,ownership yubihsm2-sdk/share/yubihsm-sdk/licenses \
    "$pkgdir/usr/share/licenses/$pkgname/third-party"

  # udev rule
  # NB: /usr/share/libalpm/hooks/30-systemd-udev-reload.hook triggers on installation
  # of this file, so we don't need additional post_{install,upgrade} scripts
  install -Dm644 -t "$pkgdir/usr/lib/udev/rules.d" 70-yubihsm2.rules

  # sample systemd service
  install -Dm644 -t "$pkgdir/usr/lib/systemd/system" yubihsm-connector.service
  install -Dm644 -t "$pkgdir/etc" yubihsm-connector.yaml
}
