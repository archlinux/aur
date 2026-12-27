# Maintainer: marcool04
# Contributor: Keith Vassallo <keith at vassallo dot cloud>
# Partly based on digimem-bin PKGBUILD by upstream creator K. Vassallo
pkgname=digimem
_upstream_name=digikam-memories-sync
pkgver=0.5.0
pkgrel=1
pkgdesc="Two-way face sync between digiKam and Nextcloud Memories"
arch=('any')
url="https://github.com/keithvassallomt/$_upstream_name"
license=('GPL-3.0-or-later')
depends=(
    'python'
    'python-keyring'
    'python-psutil'
    'python-pyyaml'
)
makedepends=(
    'python-build'
    'python-installer'
    'python-setuptools'
    'python-wheel'
)
optdepends=(
    'python-pymysql: digiKam libraries kept in MySQL or MariaDB'
    'python-psycopg2: digiKam libraries kept in PostgreSQL'
    'openssh: reaching a remote digiKam or Nextcloud database over an SSH tunnel'
    'org.freedesktop.secrets: somewhere to keep the Nextcloud app password other than a file'
)
conflicts=("${pkgname}-bin")
source=(
    "${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz"
    "${pkgname}.service"
    'linux-only.patch'
)
sha256sums=('0a8fd04e79846adbf27b84350e9692877a853e7ac8927c60aa8e95f36c054d9f'
            '6d2a621e3653a18fc9e20f103f160cdc3f026898222760924c8bbce7394cfed9'
            '5aec14555ff70e1748833885f4c57033533b0adddf82da4f0200305c41188693')

prepare() {
    cd "${_upstream_name}-${pkgver}"
    patch --forward --strip=1 --input="${srcdir}/linux-only.patch"
    rm "digimem/macos_notify.py"
}

build() {
    cd "${_upstream_name}-${pkgver}"
    python -m build --wheel --no-isolation
}

package() {
    cd "${_upstream_name}-${pkgver}"
    python -m installer --destdir="${pkgdir}" dist/*.whl
    install -v -Dm644 "${srcdir}/${pkgname}.service" \
        "${pkgdir}/usr/lib/systemd/user/${pkgname}.service"
}
