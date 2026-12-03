# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=sqlkit-bin
_pkgname=sqlkit
pkgver=1.0.5
pkgrel=1
pkgdesc="SQL client and database GUI for PostgreSQL, MySQL, SQLite, DuckDB and many more"
arch=('x86_64')
url="https://github.com/geek-fun/sqlkit"
license=('Apache-2.0')
depends=('gtk3' 'webkit2gtk-4.1')
optdepends=('libayatana-appindicator: tray icon'
            'java-runtime: JDBC bridge for databases without a native driver')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
source=("${_pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/geek-fun/sqlkit/v${pkgver}/LICENSE")
source_x86_64=("${_pkgname}-${pkgver}-x86_64.deb::${url}/releases/download/v${pkgver}/SqlKit_${pkgver}_amd64.deb")
noextract=("${_pkgname}-${pkgver}-x86_64.deb")
sha256sums=('c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4')
sha256sums_x86_64=('bbe9556576b7b33b4e4377e69c309cd3d9f5b833d56720e868a8bbff0f39ea08')

package() {
  bsdtar -xOf "${_pkgname}-${pkgver}-${CARCH}.deb" 'data.tar.*' | bsdtar -xpf - -C "${pkgdir}"
  sed -i 's/^Comment=A Tauri App$/Comment=SQL client and database GUI/' "${pkgdir}/usr/share/applications/SqlKit.desktop"
  find "${pkgdir}" -type d -exec chmod 755 {} +
  install -Dm644 "${_pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
