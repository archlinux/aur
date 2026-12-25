pkgname=addwater-bin
pkgver=1.3
pkgrel=2
pkgdesc="Installer for the Firefox GNOME theme (binary release)"
arch=('any')
url="https://github.com/largestgithubuseronearth/addwater"
license=('GPL-3.0-or-later')
depends=(
  'glib2'
  'gtk4>=4.22'
  'libadwaita>=1.9.0'
  'libportal>=0.9.1'
  'libportal-gtk4>=0.9.1'
  'python'
  'python-gobject'
  'python-packaging'
  'python-requests'
)
makedepends=('ostree')
provides=("addwater=${pkgver}")
conflicts=('addwater' 'addwater-git')
_commit='762b213986b3f74ef012939b104370ee8641fbf1bdd7f91c38a4a89d94d6743c'
_locale_commit='8253def13d8676cdf12443914b7e0c82fe34241a66af42eb29b0e67b6d8b0c4f'

prepare() {
  local repo="${srcdir}/repo"
  ostree --repo="$repo" init --mode=bare-user-only
  ostree --repo="$repo" remote add --force --no-gpg-verify flathub https://dl.flathub.org/repo/
  ostree --repo="$repo" pull --http-header='User-Agent=curl/8.20.0' flathub "$_commit" "$_locale_commit"
  rm -rf "${srcdir}/app" "${srcdir}/locale"
  ostree --repo="$repo" checkout --user-mode "$_commit" app
  ostree --repo="$repo" checkout --user-mode "$_locale_commit" locale

  local version
  version=$(sed -nE '/<release version="/ { s/.*<release version="([^"]+)".*/\1/p; q; }' \
    app/files/share/metainfo/dev.qwery.AddWater.metainfo.xml)
  if [[ "$version" != "$pkgver" ]]; then
    error "Expected ${pkgver}, got Flathub release ${version}"
    return 1
  fi
  sed -i 's|/app/share/|/usr/share/|g' app/files/bin/addwater
}

package() {
  install -Dm755 app/files/bin/addwater "${pkgdir}/usr/bin/addwater"
  install -d "${pkgdir}/usr/share"
  cp -r app/files/share/{applications,icons,metainfo} "${pkgdir}/usr/share/"
  rm "${pkgdir}/usr/share/applications/mimeinfo.cache" \
    "${pkgdir}/usr/share/icons/hicolor/icon-theme.cache"
  install -Dm644 app/files/share/glib-2.0/schemas/*.gschema.xml -t "${pkgdir}/usr/share/glib-2.0/schemas/"

  cp -r app/files/share/addwater "${pkgdir}/usr/share/"
  find "${pkgdir}/usr/share/addwater" -name __pycache__ -type d -prune -exec rm -r {} +
  local translation language
  for translation in locale/files/*/share/*/LC_MESSAGES/addwater.mo; do
    language=${translation%/LC_MESSAGES/*}
    install -Dm644 "$translation" "${pkgdir}/usr/share/locale/${language##*/}/LC_MESSAGES/addwater.mo"
  done
}
