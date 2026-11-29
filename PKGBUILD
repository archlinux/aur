# Maintainer: Muflone http://www.muflone.com/contacts/english/
# Contributor: Lucas Nascimento <lucasnascimento95@gmail.com>
# Contributor: Arne Hoch <arne@derhoch.de>

_pkgname=dbeaver
pkgname=dbeaver-ce-bin
pkgver=26.2.5.2
pkgrel=2
pkgdesc="Free universal SQL Client for developers and database administrators (community edition)"
arch=('x86_64' 'aarch64')
url="https://dbeaver.io/"
license=("Apache-2.0")
depends=('java-runtime>=17' 'gtk3' 'gtk-update-icon-cache' 'libsecret')
conflicts=('dbeaver')
provides=('dbeaver')
source=("io.dbeaver.DBeaver.desktop"
        "${pkgname}.sh"
        "${pkgname}.install")
source_aarch64=("${_pkgname}-${pkgver}.linux-aarch64.tar.gz"::"https://github.com/dbeaver/dbeaver/releases/download/${pkgver}/dbeaver-ce-${pkgver}-linux-aarch64.tar.gz")
source_x86_64=("${_pkgname}-${pkgver}.linux-x86_64.tar.gz"::"https://github.com/dbeaver/dbeaver/releases/download/${pkgver}/dbeaver-ce-${pkgver}-linux-x86_64.tar.gz")
sha256sums=('9480a7d08f680e10c399db070c5a04cbabf282442602a2ef83d1159fe7c3e88b'
            '406a2980806c394670e88b1ae70134900be376c2ea4a4216610591cc8b557526'
            '603f7aa912685b69ca558ca7586585b7a314ca1b743be574db7bcd7a31c2ea2d')
sha256sums_x86_64=('315ab02e6e4bb09d6fe43ab156ceb22def1d074d911558795bd2ee8fdc0f4b6b')
sha256sums_aarch64=('1cd92d8ccb7461fce787d35258bbf24104f5059871bef235c6445a5e3ea843aa')
install="${pkgname}.install"

prepare() {
  cd "dbeaver/plugins/com.sun.jna_5.19.1.v20260612-1000/com/sun/jna"
  for _dir in win32
  do
    if [[ "linux-${CARCH//_/-}" != "${_dir}" ]]; then
      rm -rf "./${_dir}"
    fi
  done
}

package() {
  # Initially install everything into /usr/lib/dbeaver
  install -m 755 -d "${pkgdir}/usr/lib"
  cp -r "dbeaver" "${pkgdir}/usr/lib/${_pkgname}"

  # Move shared data to /usr/share/dbeaver
  cd "${pkgdir}/usr/lib/${_pkgname}"
  rm "dbeaver-ce.desktop"
  install -m 755 -d "${pkgdir}/usr/share/${_pkgname}"
  for _file in configuration features p2 .eclipseproduct dbeaver.ini readme.txt
  do
    mv "${_file}" "${pkgdir}/usr/share/${_pkgname}"
    ln -s "/usr/share/${_pkgname}/${_file}" .
  done

  # Install additional licenses
  install -m 755 -d "${pkgdir}/usr/share/licenses"
  mv licenses "${pkgdir}/usr/share/licenses/${pkgname}"
  ln -s "/usr/share/licenses/${pkgname}" "${pkgdir}/usr/lib/${_pkgname}/licenses"

  # Install icons
  install -m 755 -d "${pkgdir}/usr/share/pixmaps"
  mv dbeaver.png "${pkgdir}/usr/share/pixmaps/${_pkgname}.png"
  mv icon.xpm "${pkgdir}/usr/share/pixmaps/${_pkgname}.xpm"

  # Install executable script into /usr/bin
  install -m 755 -d "${pkgdir}/usr/bin"
  install -m 755 "${srcdir}/${pkgname}.sh" "${pkgdir}/usr/bin/dbeaver"

  # Install application launcher into /usr/share/applications
  install -m 755 -d "${pkgdir}/usr/share/applications"
  install -m 755 -t "${pkgdir}/usr/share/applications" "${srcdir}/io.dbeaver.DBeaver.desktop"
}
