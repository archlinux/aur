# Maintainer: Eugene Flanagin <eflanagin@pm.me>
# Brandish 4 English is Copyright (C) 2026 by Eugene Flanagin. Licensed under GPL-3.0-or-later.
# Installer/launcher only - contains no game data; the player supplies their own Brandish 4 disc.
_repo_url="https://github.com/eugenesflanagin-spec/brandish4-en"
_tarball_sha256="d3bf45f94900252c07fdedc7d8b0e26880b3d3aca80483e1358f3ec9ee9f8d37"

pkgname=brandish4-en
pkgver=0.1.1
pkgrel=1
pkgdesc="Installer and launcher for the Brandish 4 (Falcom, 1998) English fan translation - needs your own game disc"
arch=('any')
url="$_repo_url"
license=('GPL-3.0-or-later' 'CC-BY-NC-4.0')
depends=('python' 'wine')
optdepends=('gamescope: sharp integer scaling, full screen (used by default when installed)'
            'zenity: dialogs when started from the menu'
            'kdialog: dialogs when started from the menu (KDE)'
            'libnotify: notifications when started from the menu without zenity, kdialog or a terminal'
            'otf-ipafont: Japanese font (monospaced IPAGothic) for the text that is still Japanese'
            'noto-fonts-cjk: Japanese font for the text that is still Japanese')
source=("$pkgname-$pkgver.tar.gz::$_repo_url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=("$_tarball_sha256")

check() {
  cd "$pkgname-$pkgver"
  python -I -c 'import sys; sys.path.insert(0, "."); import brandish4en.cli'
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 brandish4-en "$pkgdir/usr/bin/brandish4-en"
  install -d "$pkgdir/usr/share/brandish4-en"
  cp -r brandish4en data "$pkgdir/usr/share/brandish4-en/"
  find "$pkgdir/usr/share/brandish4-en" -name __pycache__ -type d -prune -exec rm -rf {} +
  install -Dm644 packaging/brandish4-en.desktop "$pkgdir/usr/share/applications/brandish4-en.desktop"
  install -Dm644 packaging/brandish4-en.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/brandish4-en.svg"
  install -Dm644 docs/brandish4-en.1 "$pkgdir/usr/share/man/man1/brandish4-en.1"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 LICENSE-TRANSLATION "$pkgdir/usr/share/licenses/$pkgname/LICENSE-TRANSLATION"
  install -Dm644 README.md CREDITS.md CHANGELOG.md docs/USER-GUIDE.md docs/USER-GUIDE.pdf docs/MANUAL.md docs/MANUAL.pdf -t "$pkgdir/usr/share/doc/$pkgname/"
}
