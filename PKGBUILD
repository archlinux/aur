# Maintainer: Monjaris <200353384+Monjaris@users.noreply.github.com>
pkgname=low-level-tweaks-git
pkgver=0.1.0.r2.g98b326c
pkgrel=1
pkgdesc='A staged, recoverable Qt application for Linux boot configuration'
arch=('any')
url='https://github.com/monjaris/LLTweaks'
license=('GPL-3.0-or-later')
depends=('python' 'python-pyside6' 'polkit')
makedepends=('git')
optdepends=(
  'efibootmgr: manage EFI boot entries'
  'grub: manage GRUB configuration and boot entries'
  'plymouth: manage Plymouth themes'
)
provides=('low-level-tweaks')
conflicts=('low-level-tweaks')
source=("$pkgname::git+https://github.com/monjaris/LLTweaks.git#branch=main")
sha256sums=('SKIP')

pkgver() {
  cd "$srcdir/$pkgname"
  printf '0.1.0.r%s.g%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

package() {
  local app_dir="$pkgdir/usr/lib/low-level-tweaks"
  install -d "$app_dir" "$pkgdir/usr/bin"
  cp -a "$srcdir/$pkgname/lltweaks" "$app_dir/"
  install -m 644 "$srcdir/$pkgname/main.py" "$app_dir/main.py"
  install -Dm644 "$srcdir/$pkgname/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"

  cat > "$pkgdir/usr/bin/low-level-tweaks" <<'LAUNCHER'
#!/bin/sh
exec /usr/bin/python3 /usr/lib/low-level-tweaks/main.py "$@"
LAUNCHER
  chmod 755 "$pkgdir/usr/bin/low-level-tweaks"

  install -Dm644 /dev/stdin "$pkgdir/usr/share/applications/low-level-tweaks.desktop" <<'DESKTOP'
[Desktop Entry]
Type=Application
Name=Low-Level Tweaks
Comment=Manage Linux boot settings with staged changes
Exec=low-level-tweaks
Terminal=false
Categories=System;Settings;
StartupNotify=true
DESKTOP
}
