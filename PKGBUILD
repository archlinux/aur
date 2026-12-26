# Maintainer: Monjaris <200353384+Monjaris@users.noreply.github.com>
pkgname=low-level-tweaks-git
pkgver=0.1.0.r3.g7e2d9d6
pkgrel=3
pkgdesc='A staged, recoverable Qt application for Linux boot configuration'
arch=('any')
url='https://github.com/monjaris/LLTweaks'
license=('GPL-3.0-or-later')
depends=('python' 'pyside6' 'polkit')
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
  cp -a "$srcdir/$pkgname/src/lltweaks" "$app_dir/"
  install -Dm644 "$srcdir/$pkgname/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"

  cat > "$pkgdir/usr/bin/low-level-tweaks" <<'LAUNCHER'
#!/bin/sh
export PYTHONPATH="/usr/lib/low-level-tweaks${PYTHONPATH:+:$PYTHONPATH}"
exec /usr/bin/python3 -m lltweaks "$@"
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
Keywords=boot;bootloader;EFI;GRUB;Plymouth;settings;
StartupNotify=true
DESKTOP
}
