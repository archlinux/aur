# Original Maintainer: bko <aur at bil dot co dot ua>
# Maintainer: higorslva <higor.slva at outlook dot com>
# Contributor: Juan Francisco Miranda <aurarchlinux.sleek355 at passfwd dot com>

pkgname=pgadmin4-server-bin
pkgver=9.20
pkgrel=1
pkgdesc='The core server package for pgAdmin (binary from Debian). pgAdmin is the most popular administration platform for PostgreSQL.'
arch=('x86_64')
url='https://www.pgadmin.org/'
license=('PostgreSQL')
makedepends=('python-pip' 'libarchive')
depends=('python' 'libedit' 'krb5' 'sqlite' 'postgresql-libs')
provides=('pgadmin4-server')
conflicts=('pgadmin4-server')

# The requirements URL points to the released tag, with '.' replaced by '_' in the version
source=(
  "pgadmin4-server-${pkgver}-x86_64.deb::https://ftp.postgresql.org/pub/pgadmin/pgadmin4/apt/trixie/dists/pgadmin4/main/binary-amd64/pgadmin4-server_${pkgver}-1.trixie_amd64.deb"
  "requirements-${pkgver}.txt::https://raw.githubusercontent.com/pgadmin-org/pgadmin4/refs/tags/REL-${pkgver//./_}/requirements.txt"
)

# Real SHA256 of the pinned requirements file (maintained by the update script)
sha256sums=('c0c43dd3dacfaa751d3c9911073086a163ac04c180f6c6eface342d0553095b9'
            'c06a2e89776158160f3ad9decd63c0c194c5185d148cb3022445c58c8e9e3706')

prepare() {
  msg2 "Extracting the debian package..."
  mkdir -p "${srcdir}/deb-content"
  
  bsdtar -xf "pgadmin4-server-${pkgver}-x86_64.deb" -C "${srcdir}"
  # bsdtar auto-detects the compression (data.tar.xz on Debian, data.tar.zst on Ubuntu)
  bsdtar -xf "${srcdir}"/data.tar.* -C "${srcdir}/deb-content"

  sed -i "s|ALLOW_SAVE_TUNNEL_PASSWORD = False|ALLOW_SAVE_TUNNEL_PASSWORD = True|" "${srcdir}/deb-content/usr/pgadmin4/web/config.py"
}

build() {
  msg2 "Creating isolated Python virtual environment..."
  cd "${srcdir}/deb-content/usr/pgadmin4"
  
  rm -rf venv
  python -m venv venv

  msg2 "Installing dependencies via pip (exact version ${pkgver})..."
  ./venv/bin/python -m pip install --upgrade pip setuptools wheel
  ./venv/bin/python -m pip install --no-cache-dir -r "${srcdir}/requirements-${pkgver}.txt"
}

package() {
  msg2 "Installing files into the package..."
  cp -r "${srcdir}/deb-content/usr" "${pkgdir}/"

  msg2 "Safely cleaning absolute VENV paths..."
  ln -sf python "${pkgdir}/usr/pgadmin4/venv/bin/python3"
  
  # Only alter text files inside the virtual environment
  find "${pkgdir}/usr/pgadmin4/venv/bin" -type f -executable -exec grep -Il '' {} + | xargs sed -i "s|${srcdir}/deb-content||g"
  
  install -dm755 "${pkgdir}/var/lib/pgadmin"
  install -dm755 "${pkgdir}/var/log/pgadmin"
}
