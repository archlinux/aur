# Maintainer: RandomChugokujin <randomchugokujin@tutamail.com>

pkgname=pkinit-tools-git
pkgver=r13.0f0cfa5
pkgrel=1
pkgdesc='Tools for Kerberos PKINIT and relaying to AD CS'
arch=('any')
url='https://github.com/dirkjanm/PKINITtools'
license=('MIT')
depends=(
  'python'
  'impacket'
  'python-minikerberos'
  'python-asn1crypto'
  'python-oscrypto'
  'python-cryptography'
  'python-pyasn1'
)
makedepends=('git')
provides=('pkinit-tools')
conflicts=('pkinit-tools')
source=("PKINITtools::git+${url}.git")
sha256sums=('SKIP')

pkgver() {
  cd PKINITtools
  printf 'r%s.%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

prepare() {
  cd PKINITtools
  # Use the system interpreter rather than whichever Python is first in PATH.
  sed -i '1c#!/usr/bin/python' gettgtpkinit.py getnthash.py gets4uticket.py
}

check() {
  cd PKINITtools
  local tool
  for tool in gettgtpkinit getnthash gets4uticket; do
    PYTHONDONTWRITEBYTECODE=1 /usr/bin/python "${tool}.py" --help > /dev/null
  done
}

package() {
  cd PKINITtools
  local tool
  install -dm755 "$pkgdir/usr/bin"
  for tool in gettgtpkinit getnthash gets4uticket; do
    install -Dm755 "${tool}.py" "$pkgdir/usr/share/pkinit-tools/${tool}.py"
    ln -s "/usr/share/pkinit-tools/${tool}.py" "$pkgdir/usr/bin/${tool}.py"
    ln -s "${tool}.py" "$pkgdir/usr/bin/$tool"
  done

  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  # This is a site-specific example, not a drop-in replacement for Impacket.
  install -Dm644 ntlmrelayx/httpattack.py \
    "$pkgdir/usr/share/doc/$pkgname/examples/ntlmrelayx/httpattack.py"
}
