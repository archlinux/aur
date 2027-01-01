# Maintainer: Matthias Schabhüttl <aur@mschabhuettl.dev>
pkgname=openconnect-saml
pkgver=0.34.1
pkgrel=1
pkgdesc='OpenConnect wrapper with Azure AD (SAML) SSO support for Cisco SSL-VPNs'
arch=('any')
url='https://github.com/mschabhuettl/openconnect-saml'
license=('GPL-3.0-only')
depends=(
  'python>=3.10'
  'openconnect'
  'python-attrs'
  'python-colorama'
  'python-keyring'
  'python-lxml'
  'python-prompt_toolkit'
  'python-pyqt6'
  'python-pyqt6-webengine'
  'python-pysocks'
  'python-pyxdg'
  'python-requests'
  'python-structlog'
  'python-toml'
)
optdepends=(
  'ocproxy: VPN without root (--socks, --forward)'
  'python-rich: interactive terminal interface and nicer status output'
  'python-playwright: login in Chromium (--browser chrome)'
  'python-cryptography: STRAP session binding (--strap) and encrypted profile exports'
  'keepassxc: one-time codes from KeePassXC'
  'bitwarden-cli: one-time codes from Bitwarden'
  '1password-cli: one-time codes from 1Password'
  'pass: one-time codes from pass (with pass-otp)'
  'pass-otp: one-time codes from pass'
)
makedepends=('python-build' 'python-installer' 'python-hatchling')
source=("openconnect-saml-${pkgver}.tar.gz::https://github.com/mschabhuettl/openconnect-saml/archive/v${pkgver}.tar.gz")
sha256sums=('e99d403a66d818d5a0f21e764a0354bb59a03f00d0ae31c3b44d9d792cd57ca0')

build() {
  cd "$pkgname-$pkgver"
  python -m build --wheel --no-isolation
}

package() {
  cd "$pkgname-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
}
