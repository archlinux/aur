# Maintainer: lingdianshiren <ldsrwu@foxmail.com>

pkgname=ipclue
pkgver=0.3.5
pkgrel=1
pkgdesc="GeoClue2-compatible IP location service"
arch=('x86_64')
url="https://github.com/lingdiansr/ipclue"
license=('GPL-3.0-or-later')
# gcc-libs 自 2026-12 拆分,按 NEEDED 精确声明 libgcc;其余为 jq 子进程、systemd
# 单元/sysusers 与 D-Bus 策略/激活文件
depends=('glibc' 'libgcc' 'jq>=1.8.2' 'systemd' 'dbus')
makedepends=('rust')
conflicts=('geoclue')
provides=('geoclue')
backup=('etc/ipclue/config.toml')
install=ipclue.install
options=('!lto')
source=("$pkgname-$pkgver.tar.gz::https://github.com/lingdiansr/ipclue/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('c2a70c4643a238cefd72d170089b5b4d6f0d4908eb8619cd8587ad4645878811')

prepare() {
  cd "$srcdir/$pkgname-$pkgver"
  cargo fetch --locked
}

build() {
  cd "$srcdir/$pkgname-$pkgver"
  cargo build --release --locked --offline
}

package() {
  cd "$srcdir/$pkgname-$pkgver"

  install -Dm755 target/release/ipclue "$pkgdir/usr/bin/ipclue"
  install -Dm640 etc/ipclue/config.toml "$pkgdir/etc/ipclue/config.toml"
  install -d "$pkgdir/etc/ipclue/presets"
  install -m644 etc/ipclue/presets/*.toml "$pkgdir/etc/ipclue/presets/"
  install -Dm644 etc/systemd/ipclue.service "$pkgdir/usr/lib/systemd/system/ipclue.service"
  install -Dm644 dbus/org.freedesktop.GeoClue2.conf "$pkgdir/usr/share/dbus-1/system.d/org.freedesktop.GeoClue2.conf"
  install -Dm644 dbus/org.freedesktop.GeoClue2.service "$pkgdir/usr/share/dbus-1/system-services/org.freedesktop.GeoClue2.service"
  install -Dm644 packaging/common/ipclue.sysusers "$pkgdir/usr/lib/sysusers.d/ipclue.conf"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -d "$pkgdir/usr/share/doc/$pkgname"
  install -m644 README.md CHANGELOG.md SECURITY.md "$pkgdir/usr/share/doc/$pkgname/"
}
