pkgname=bobby-bin
pkgver=51.0.2
pkgrel=2
pkgdesc="View SQLite databases (binary release)"
arch=('x86_64')
url="https://github.com/hbons/Bobby"
license=('GPL-3.0-or-later')
depends=('glib2' 'glibc' 'gtk4' 'libadwaita' 'libgcc' 'pango')
provides=("bobby=${pkgver}")
conflicts=('bobby' 'bobby-git')
# Upstream links SQLite statically into Bobby. It cannot use a separate shared library.
makedepends=('ostree')
_commit='9051e100761758d87c35230e7ed398a2b86baa843c7e6125a7f87dc73e1b8673'

prepare() {
  local repo="${srcdir}/repo"
  ostree --repo="$repo" init --mode=bare-user-only
  ostree --repo="$repo" remote add --force --no-gpg-verify flathub https://dl.flathub.org/repo/
  ostree --repo="$repo" pull --http-header='User-Agent=curl/8.20.0' flathub "$_commit"
  rm -rf "${srcdir}/app"
  ostree --repo="$repo" checkout --user-mode "$_commit" app

  local version
  version=$(sed -nE '/<release version="/ { s/.*<release version="([^"]+)".*/\1/p; q; }' \
    app/files/share/metainfo/studio.planetpeanut.Bobby.metainfo.xml)
  if [[ "$version" != "$pkgver" ]]; then
    error "Expected ${pkgver}, got Flathub release ${version}"
    return 1
  fi
}

package() {
  install -Dm755 app/files/bin/bobby "${pkgdir}/usr/bin/bobby"
  install -d "${pkgdir}/usr/share"
  cp -r app/files/share/{applications,icons,metainfo} "${pkgdir}/usr/share/"
  rm "${pkgdir}/usr/share/applications/mimeinfo.cache" \
    "${pkgdir}/usr/share/icons/hicolor/icon-theme.cache"
  install -Dm644 app/files/share/glib-2.0/schemas/*.gschema.xml -t "${pkgdir}/usr/share/glib-2.0/schemas/"
}
