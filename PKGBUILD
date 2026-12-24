# Maintainer: clague <clague@users.noreply.github.com>
pkgname=aether-sddm-git
_pkgname=aether-sddm
pkgver=r11.g194f112
pkgrel=1
pkgdesc='Aether Shell login theme for SDDM'
arch=('any')
url='https://github.com/clague/aether-sddm'
license=('GPL-3.0-only')
depends=(
  'sddm'
  'qt6-declarative'
  'qt6-5compat'
  'qt6-multimedia'
  'qt6-svg'
  'qt6-m3shapes-git'
  'python'
  'file'
)
provides=("$_pkgname")
conflicts=("$_pkgname")
install=aether-sddm.install
options=(!strip)
source=("$_pkgname::git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd "$_pkgname"
  printf 'r%s.g%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

package() {
  local theme="$pkgdir/usr/share/sddm/themes/aether"

  install -d "$theme/assets/google-sans-flex" "$theme/scripts"
  install -m644 "$_pkgname"/{Main.qml,metadata.desktop,aether-sddm.qmlproject,theme.conf,theme.conf.template} "$theme/"
  cp -r "$_pkgname/components" "$_pkgname/singletons" "$theme/"
  install -m755 "$_pkgname/scripts/sync.sh" "$theme/scripts/sync.sh"
  install -Dm755 "$_pkgname/scripts/setup.sh" "$pkgdir/usr/bin/aether-sddm-setup"
  install -m644 \
    "$_pkgname/assets/google-sans-flex/GoogleSansFlex.ttf" \
    "$_pkgname/assets/google-sans-flex/LICENSE" \
    "$theme/assets/google-sans-flex/"
  install -Dm644 "$_pkgname/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
