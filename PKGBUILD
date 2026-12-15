pkgname=hylki-git
pkgver=2.1.3.r53.gd80093a
pkgrel=1
pkgdesc="GNOME email and calendar client (Git version)"
arch=('x86_64' 'aarch64')
url="https://hylki.hyprlab.co"
license=('AGPL-3.0-or-later')
depends=(
  'cairo'
  'dbus'
  'gdk-pixbuf2'
  'glib2'
  'glibc'
  'graphene'
  'gtk4>=4.14'
  'libadwaita>=1.7'
  'libgcc'
  'libsoup3'
  'openssl'
  'pango'
  'poppler-glib'
  'sqlcipher'
  'wayland'
  'webkitgtk-6.0>=2.44'
)
makedepends=('cargo' 'clang' 'gettext' 'git' 'pkgconf')
optdepends=(
  'gnome-control-center: manage GNOME Online Accounts'
  'gnupg: OpenPGP and S/MIME support'
  'nautilus-python: attach files from GNOME Files'
  'org.freedesktop.secrets: store credentials and the mail cache key'
  'xdg-utils: open sign-in links when the desktop portal is unavailable'
)
provides=("hylki=${pkgver}")
conflicts=('hylki' 'hylki-bin')
options=('!debug' '!lto' '!strip')
source=('git+https://github.com/hyprlab/hylki.git')
sha256sums=('SKIP')

pkgver() {
  cd hylki
  git describe --tags --long --abbrev=7 --match 'v[0-9]*' --exclude '*-beta*' |
    sed -E 's/^v//; s/-([0-9]+)-g/.r\1.g/'
}

prepare() {
  cd hylki
  cargo fetch --locked --target "${CARCH}-unknown-linux-gnu"
}

build() {
  cd hylki
  # Use Arch SQLCipher for the encrypted mail cache.
  export LIBSQLITE3_SYS_USE_PKG_CONFIG=1
  cargo build --release --frozen --bin hylki
  tools/build-locale.sh
  msgfmt --desktop --template=data/co.hyprlab.Hylki.desktop -d po -o co.hyprlab.Hylki.desktop
  msgfmt --xml --template=data/co.hyprlab.Hylki.metainfo.xml -d po -o co.hyprlab.Hylki.metainfo.xml
}

package() {
  cd hylki
  install -Dm755 target/release/hylki "${pkgdir}/usr/bin/hylki"
  install -Dm644 co.hyprlab.Hylki.desktop data/co.hyprlab.Hylki.Calendar.desktop \
    -t "${pkgdir}/usr/share/applications"
  install -Dm644 co.hyprlab.Hylki.metainfo.xml -t "${pkgdir}/usr/share/metainfo"
  cp -R po/.build "${pkgdir}/usr/share/locale"
  cd data
  local icon
  for icon in icons/hicolor/{256x256,512x512}/apps/co.hyprlab.Hylki.png \
              icons/hicolor/scalable/apps/co.hyprlab.Hylki.svg \
              icons/hicolor/symbolic/apps/co.hyprlab.Hylki-symbolic.svg; do
    install -Dm644 "${icon}" "${pkgdir}/usr/share/${icon}"
  done
}
