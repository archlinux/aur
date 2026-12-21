# Maintainer: Alex March <alex at hosaka dot cc>

pkgbase=limen
pkgname=(limen limen-mkinitcpio limen-dracut)
pkgver=0.6.0
pkgrel=1
pkgdesc='Boot entry and snapshot automation for the Limine bootloader'
arch=('x86_64')
url='https://code.hosaka.cc/hosaka/limen'
license=('GPL-3.0-or-later')
makedepends=('zig>=0.17.1' 'zig<0.18')
source=("$pkgbase-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz" 'limen-dracut.hook')
sha256sums=('2f10cd9051350085a1b5610f8769ce8b629f22bad122c243c0e34c0c8b765933'
  '6eb7b45067a54c38028224e6f70dc3cd6581f848159ba154028e48687a83e2d9')

build() {
  cd "$pkgbase"
  export ZIG_GLOBAL_CACHE_DIR="$srcdir/zig-global-cache"
  zig build -Doptimize=ReleaseSafe -Dtarget="$CARCH-linux" --build-id=sha1 --summary all
}

check() {
  cd "$pkgbase"
  export ZIG_GLOBAL_CACHE_DIR="$srcdir/zig-global-cache"
  zig build test --summary all
}

package_limen() {
  depends=('limine')
  optdepends=(
    'limen-mkinitcpio: snapshot entries with mkinitcpio'
    'limen-dracut: snapshot entries with dracut'
    'snapper: snapshot entries'
    'sbctl: Secure Boot'
  )
  conflicts=(
    'limine-entry-tool'
    'limine-mkinitcpio-hook'
    'limine-dracut-support'
    'limine-snapper-sync'
    'limine-snapper-sync-git'
    'limine-snapper-cli'
  )
  backup=('etc/limen.conf')
  install=limen.install

  cd "$pkgbase"
  install -Dm755 zig-out/bin/limen -t "$pkgdir/usr/bin"
  install -Dm644 dist/arch/hooks/00-limen-guard.hook dist/arch/hooks/95-limen.hook \
    -t "$pkgdir/usr/share/libalpm/hooks"
  install -Dm755 dist/snapper/plugins/50-limen -t "$pkgdir/usr/lib/snapper/plugins"
  install -Dm644 dist/limen.conf -t "$pkgdir/etc"
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/limen"
  install -Dm644 docs/*.md -t "$pkgdir/usr/share/doc/limen/docs"
}

package_limen-mkinitcpio() {
  pkgdesc="mkinitcpio hook for limen's snapshot entries"
  depends=('limen' 'mkinitcpio')
  backup=('etc/mkinitcpio.conf.d/limen.conf')

  cd "$pkgbase"
  install -Dm644 dist/arch/initcpio/install/limen-overlay -t "$pkgdir/usr/lib/initcpio/install"
  install -Dm644 dist/arch/mkinitcpio.conf.d/limen.conf -t "$pkgdir/etc/mkinitcpio.conf.d"
}

package_limen-dracut() {
  pkgdesc="dracut configuration for limen's snapshot entries"
  depends=('limen' 'dracut')

  cd "$pkgbase"
  install -Dm644 dist/dracut/limen.conf -t "$pkgdir/usr/lib/dracut/dracut.conf.d"
  install -Dm644 "$srcdir/limen-dracut.hook" \
    "$pkgdir/usr/share/libalpm/hooks/90-limen-dracut.hook"
}
