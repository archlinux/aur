pkgname=agent-f-git
pkgver=0.5.7.r1.g0fd0d47
pkgrel=1
pkgdesc="Let AI agents work in your running Firefox (git version)"
arch=('any')
url="https://github.com/drubino-mozilla/agent-f"
license=('MPL-2.0')
depends=('python' 'python-mcp1' 'uvicorn')
makedepends=('git' 'python-build' 'python-hatchling' 'python-installer')
optdepends=('firefox: connect a local profile with the Agent F extension')
provides=("agent-f=${pkgver}")
conflicts=('agent-f')
source=("git+${url}.git#branch=main"
        'agent_f.json'
        'agent-f-broker.service')
sha256sums=('SKIP'
            'f283d332c98271c1c780299f1f2488b14d34521b5dd5daa62db5bcb1fc8fb67c'
            '32d143b07dfd57ecb541820082feb936b7525fffd745571b11bc2758a484fb5b')

pkgver() {
  cd agent-f
  git describe --long --tags --abbrev=7 | sed -E 's/^v//;s/-([0-9]+)-g/.r\1.g/'
}

build() {
  cd "agent-f/broker"
  python -m build --wheel --no-isolation
}

package() {
  cd "agent-f"
  python -m installer --prefix=/usr --destdir="${pkgdir}" broker/dist/*.whl
  install -Dm755 host/agent_f_host.py "${pkgdir}/usr/lib/agent-f/agent_f_host.py"
  sed -i '1i#!/usr/bin/python' "${pkgdir}/usr/lib/agent-f/agent_f_host.py"
  install -Dm644 "${srcdir}/agent_f.json" "${pkgdir}/usr/lib/mozilla/native-messaging-hosts/agent_f.json"
  install -Dm644 "${srcdir}/agent-f-broker.service" "${pkgdir}/usr/lib/systemd/user/agent-f-broker.service"
}
