# Maintainer:  Vitalii Kuzhdin <vitaliikuzhdin@gmail.com>

_Name="Sideband"
pkgname="${_Name,,}"
pkgver=2.3.2
pkgrel=1
pkgdesc="Communicate with people or LXMF-compatible systems over Reticulum networks"
arch=(
  'any'
)
url="https://unsigned.io/software/Sideband.html"
_url="https://github.com/markqvist/${_Name}"
license=(
  'CC-BY-NC-SA-4.0'
)
depends=(
  'python>=3.13'
  'python-rns>=1.2.5'
  'python-lxmf>=0.9.8'
  'python-lxst>=0.4.6'
  'python-kivy>=2.3.0'
  'python-numpy>=2.0.0'
  'python-pillow>=10.2.0'
  'python-mistune>=3.0.2'
  'python-qrcode'
  # 'python-materialyoucolor>=2.0.7'
  # 'python-beautifulsoup4'
  'python-pycodec2>=4.1.0'
  'python-audioop-lts>=0.2.1'

  'hicolor-icon-theme'
  'python-cryptography'
  'python-dbus'
  'python-dnspython'
  'python-prompt_toolkit'
  'python-requests'
  'python-sh'
  'python-typing_extensions'
  'xclip'
  'xorg-xrandr'
  'xsel'
)
makedepends=(
  'python-build'
  'python-installer'
  'python-setuptools'
)
optdepends=(
  'python-watchdog: auto reload kv or py'
  'python-pysocks: proxying of MQTT connection'
  'python-firebase: FireBase data collection'
  'python-keyring: keystore'
)
provides=(
  "python-sbapp=${pkgver}"
)
conflicts=(
  'python-sbapp'
)
_pkgsrc="${_url##*/}-${pkgver}"
source=(
  "${_url}/archive/refs/tags/${pkgver}/${_pkgsrc}.tar.gz"
  # "${_pkgsrc}.rsm::${_url}/releases/download/${pkgver}/${pkgname}_${pkgver}.rsm"
)
sha256sums=('2857d8ec03a0458d6bfb9dbc6cac1461fd36adf979b997390d2232ace21d4e42')

# verify() {
#   rngit release "${_pkgsrc}.rsm" verify \
#     --signer bc7291552be7a58f361522990465165c
# }

prepare() {
  cd "${srcdir}/${_pkgsrc}"
  sed -e "s|^__version__ = .*|__version__ = \"${pkgver}\"|" \
      -i 'sbapp/main.py'
}

build() {
  cd "${srcdir}/${_pkgsrc}"
  python -m build --wheel --no-isolation
}

package() {
  local site_packages="$(python -c "import site; print(site.getsitepackages()[0])")"

  cd "${srcdir}/${_pkgsrc}"
  python -m installer --destdir="${pkgdir}" dist/*.whl

  find "sbapp" -type f -name '*.kv' -exec \
    cp -v "{}" "${pkgdir}/${site_packages}/{}" \;

  install -vDm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"

  install -vd "${pkgdir}/usr/share/licenses"
  ln -vsf "${site_packages}/sbapp-${pkgver}.dist-info/licenses" \
    "${pkgdir}/usr/share/licenses/${pkgname}"
}
