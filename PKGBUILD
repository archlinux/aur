# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>
# Contributor: parhelion73 <parhelion@tutamail.com>

pkgname=norte-bin
pkgver=1.0.0beta.9
_tag="${pkgver/beta/-beta}"
pkgrel=1
pkgdesc="Two-pane file manager on one Rust core: desktop window, terminal, CLI and MCP server for AI agents"
arch=('x86_64')
url="https://getnorte.dev"
license=('AGPL-3.0-only' 'MIT' 'Apache-2.0')
depends=('cairo' 'gdk-pixbuf2' 'glib2' 'glibc' 'gtk3' 'hicolor-icon-theme' 'libgcc' 'libsoup3' 'webkit2gtk-4.1')
provides=('norte' 'ntc')
conflicts=('norte')
options=('!strip' '!debug')
_gh="https://github.com/compilando/norte"
source=("${pkgname}-${pkgver}.deb::${_gh}/releases/download/v${_tag}/norte_${_tag}_amd64.deb"
        "${pkgname}-${pkgver}-LICENSE-AGPL::https://raw.githubusercontent.com/compilando/norte/v${_tag}/LICENSE-AGPL"
        "${pkgname}-${pkgver}-LICENSE-MIT::https://raw.githubusercontent.com/compilando/norte/v${_tag}/LICENSE-MIT"
        "${pkgname}-${pkgver}-LICENSE-APACHE::https://raw.githubusercontent.com/compilando/norte/v${_tag}/LICENSE-APACHE")
noextract=("${pkgname}-${pkgver}.deb")
sha256sums=('ecefe6f1dac963166c351797f6534d318cfc9c69f27021c99a1883e53ad638c4'
            'd8a6cc31abc16b6748c7a21f21611f5a1ec33f67d22ca23d7da1c19b95496bee'
            '2cfec6e44d3df66d098575537c4fa8cd5704ce09884135f0e6310af995f51107'
            '074e6e32c86a4c0ef8b3ed25b721ca23aca83df277cd88106ef7177c354615ff')

package() {
  bsdtar -xOf "${pkgname}-${pkgver}.deb" 'data.tar.*' | bsdtar -xf - -C "${pkgdir}"

  install -Dm644 "${pkgname}-${pkgver}-LICENSE-AGPL" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-AGPL"
  install -Dm644 "${pkgname}-${pkgver}-LICENSE-MIT" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-MIT"
  install -Dm644 "${pkgname}-${pkgver}-LICENSE-APACHE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-APACHE"
}
