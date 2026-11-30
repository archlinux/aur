# Maintainer: Rubin Simons <me@rubin55.org>

pkgname=wibu-codemeter
pkgver=9.10.8178.501
pkgrel=1
pkgdesc="Wibu-Systems CodeMeter runtime, the license server for CodeMeter protected software"
url="https://www.wibu.com/support/user/user-software.html"
arch=(x86_64)
license=(LicenseRef-Wibu)
depends=(
  fontconfig
  freetype2
  glibc
  libgcc
  libglvnd
  libice
  libsm
  libstdc++
  libx11
  libxcb
  libxext
  libxkbcommon
  libxkbcommon-x11
  systemd-libs
  xcb-util-image
  xcb-util-keysyms
  xcb-util-renderutil
  xcb-util-wm
)
provides=(codemeter)
conflicts=(codemeter)
backup=(
  etc/wibu/CodeMeter/Server.ini
  etc/wibu/CodeMeter/cmlogger-default.yaml
  etc/wibu/CodeMeter/cmservices-default.yaml
)
# Wibu binaries are protected; do not modify them.
options=(!strip)
install=$pkgname.install
_id=18348
_hash=8dba7ab094dec6267346f04fce2a2bcd
source=("codemeter_${pkgver}_amd64.deb::https://www.wibu.com/support/user/user-software/file/download/$_id.html?tx_wibudownloads_downloadlist%5BdirectDownload%5D=directDownload&tx_wibudownloads_downloadlist%5BuseAwsS3%5D=0&cHash=$_hash"
        $pkgname.tmpfiles)
sha256sums=('7cfb89652cca1f414d1e32d0585b1aea795c4d8d07d4141a535069f4cc008844'
            'ba6133a11e73880c3a24b4a1b2ddccea76b9f41007f1bb56ab890502a96fca44')

package() {
  bsdtar -xf data.tar.gz -C "$pkgdir"
  cd "$pkgdir"

  # Move files to Arch paths: no /lib, /usr/sbin or multiarch dirs
  mv usr/sbin/* usr/bin/
  mv usr/lib/x86_64-linux-gnu/jni/* usr/lib/x86_64-linux-gnu/
  rmdir usr/lib/x86_64-linux-gnu/jni
  mv usr/lib/x86_64-linux-gnu/* usr/lib/
  mv lib/systemd lib/udev usr/lib/
  rm -r usr/sbin usr/lib/x86_64-linux-gnu lib etc/init.d var

  sed -i 's|/usr/sbin|/usr/bin|' usr/lib/systemd/system/*.service etc/wibu/CodeMeter/Server.ini

  # The upstream postinst does these steps
  sed -i '/^\[Service\]/a Type=notify' usr/lib/systemd/system/codemeter.service
  echo 'm codemeter-backend-classic codemeter-logger' >> usr/lib/sysusers.d/codemeter.conf
  install -Dm644 "$srcdir/$pkgname.tmpfiles" usr/lib/tmpfiles.d/$pkgname.conf

  install -Dm644 usr/share/doc/codemeter/copyright -t usr/share/licenses/$pkgname
}
