# Maintainer: VectorFruit <vectorfruit@outlook.com>
pkgname=huawei-share-linux
pkgver=0.2.0
pkgrel=1
pkgdesc="Huawei Share (Apple-compatible) file transfer implementation for Linux"
arch=('any')
url="https://github.com/Octopustank/huawei-share-linux"
license=('GPL-3.0-only')
depends=('python' 'python-cryptography' 'python-dbus' 'python-gobject' 'gnu-netcat' 'lsof')
optdepends=(
  'gtk4: file picker and clipboard helper commands'
  'wl-clipboard: read the clipboard on Wayland'
  'xclip: read the clipboard on X11'
)
install='huawei-share-linux.install'
source=(
  "$pkgname-$pkgver.tar.gz::https://github.com/Octopustank/huawei-share-linux/archive/af4e124910b5f6afeda4ade73fec323df1bab39a.tar.gz"
  'huawei-share-linux-send-compat.patch'
  'huawei-share.sh'
  'huawei-share-daemon.sh'
  'huawei-share.service'
  'huawei-share-dbus.service'
  'huawei-share-linux.install'
)
sha256sums=(
  '1101bd2a8a8d105ef2d61bc1a78587e5de4241d09d40493774a0f118d6ae42bb'
  '33522f89cdef2a71ea38c3f7dbe3909e09bf51f44a622a023fbe6711cd8d0fd8'
  '36710cfc86a8182ad2f7dd370aeb58f6bb2fbbdfe5bac6dad965d20cc9651005'
  '69114d383b2d2ff90127fb3a033cc7a745c38914b76635b81c9fff69c3455dca'
  '24f8c3118571560e6c8ce312bf8767939e5ee848697f2ba9515de9106fd4ccd3'
  '46ffc1da3143dadbc7d7737fc91ea616a3114f4e035bff87e8d5990400dafeab'
  'da9bbd193ab588a6b530a0bd98d1f26ecbd675068b5bfb397db992c074fb5a39'
)

prepare() {
  cd "huawei-share-linux-af4e124910b5f6afeda4ade73fec323df1bab39a"
  patch -p1 --forward < "$srcdir/huawei-share-linux-send-compat.patch"
}

package() {
  cd "huawei-share-linux-af4e124910b5f6afeda4ade73fec323df1bab39a"

  install -d "$pkgdir/usr/share/huawei-share-linux"
  cp -a bin huawei_share_linux platform_linux vendor \
        LICENSE NOTICE.md README.md "$pkgdir/usr/share/huawei-share-linux/"

  install -Dm755 "$srcdir/huawei-share.sh" "$pkgdir/usr/bin/huawei-share"
  install -Dm755 "$srcdir/huawei-share-daemon.sh" "$pkgdir/usr/bin/huawei-share-daemon"
  install -Dm644 "$srcdir/huawei-share.service" "$pkgdir/usr/lib/systemd/user/huawei-share.service"
  install -Dm644 "$srcdir/huawei-share-dbus.service" "$pkgdir/usr/share/dbus-1/services/io.github.octopustank.HuaweiShare.service"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
