# Maintainer: Mikko Tuomikoski <me AT snoozyman DOT eu>

pkgname=mycel-bin
_pkgname=mycel
_appid=dev.getmycel.mycel
_tag=v0.1.0
# Mycel restarted its version numbers at 0.1.0 with the native (NSH) app.
epoch=1
pkgver=0.1.0
pkgrel=1
pkgdesc="A Typst-native workspace for notes and documents (prebuilt)"
arch=('x86_64')
url="https://github.com/getmycel/mycel"
license=('AGPL-3.0-or-later')
depends=(
  'cairo'
  'fontconfig'
  'glib2'
  'glibc'
  'graphene'
  'gtk4'
  'harfbuzz'
  'hicolor-icon-theme'
  'libgcc'
  'pango'
)
optdepends=(
  'xdg-desktop-portal-kde: native file dialogs on KDE Plasma'
  'xdg-desktop-portal-gnome: native file dialogs on GNOME'
  'xdg-desktop-portal-gtk: file dialogs on other desktops'
)
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
source=("${_pkgname}-${pkgver}-amd64.deb::${url}/releases/download/${_tag}/${_pkgname}_${pkgver}_amd64.deb"
        "LICENSE-${pkgver}::https://raw.githubusercontent.com/getmycel/mycel/${_tag}/LICENSE"
        "mycel-mime-${pkgver}.xml::https://raw.githubusercontent.com/getmycel/mycel/${_tag}/apps/desktop-mobile/src-tauri/linux/mycel-mime.xml")
noextract=("${_pkgname}-${pkgver}-amd64.deb")
sha256sums=('d5ce522db099ab865606c67032c602464f21c6176800c92b791dc111b33009d6'
            'd8a6cc31abc16b6748c7a21f21611f5a1ec33f67d22ca23d7da1c19b95496bee'
            '47a264dcff850aa66e5c8e0207beca5876a23fb9cae8c438a09632b71be41464')

prepare() {
  rm -rf deb
  mkdir deb
  bsdtar -xf "${_pkgname}-${pkgver}-amd64.deb" -C deb data.tar.gz
  bsdtar -xf deb/data.tar.gz -C deb
}

package() {
  cd deb

  cp -a usr "${pkgdir}/"
  # pacman updates the app: without its update configuration the app
  # never looks for (or offers) a newer release.
  rm "${pkgdir}/usr/lib/${_appid}/nsh/assets/nsh-updater.json"
  ln -s Mycel "${pkgdir}/usr/bin/mycel"

  # The deb has no MIME type for .mycel (shared-mime-info only knows
  # text/vnd.typst) and no thumbnailer; Mycel's own bundles used to ship both.
  install -Dm644 "${srcdir}/mycel-mime-${pkgver}.xml" \
    "${pkgdir}/usr/share/mime/packages/mycel.xml"
  install -Dm644 /dev/stdin "${pkgdir}/usr/share/thumbnailers/mycel.thumbnailer" <<'EOF'
[Thumbnailer Entry]
TryExec=Mycel
Exec=Mycel --thumbnail %i %o %s
MimeType=application/vnd.mycel+zip;
EOF

  install -Dm644 "${srcdir}/LICENSE-${pkgver}" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
