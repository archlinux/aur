# Maintainer: agony <27015 at riseup dot net>

pkgname=c7n
pkgver=0.9.53.0
pkgrel=1
_dateutil=2.9.0.post0
pkgdesc='Rules engine for cloud security, cost optimization, and governance'
arch=('any')
url='https://github.com/cloud-custodian/cloud-custodian'
license=('Apache-2.0')
depends=(
  'python'
  'python-argcomplete'
  'python-boto3'
  'python-botocore'
  'python-cryptography'
  'python-jmespath'
  'python-jsonschema'
  'python-six'
  'python-tabulate'
  'python-urllib3'
  'python-yaml'
)
makedepends=(
  'python-build'
  'python-hatchling'
  'python-installer'
)
optdepends=(
  'python-aws-xray-sdk: AWS X-Ray tracing of policy runs'
  'python-certifi: CA bundle for the webhook action'
  'python-jsonpatch: diffs in the json-diff filter of config revisions'
  'python-psutil: process metrics in run output'
  'python-pytest: test helpers of c7n.testing for policies and plugins'
  'python-setproctitle: readable process titles for custodian runs'
)
source=(
  "${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/${pkgver}.tar.gz"
  "https://files.pythonhosted.org/packages/py2.py3/p/python-dateutil/python_dateutil-${_dateutil}-py2.py3-none-any.whl"
)
noextract=("python_dateutil-${_dateutil}-py2.py3-none-any.whl")
sha256sums=('4b2bfaabe2d62f2118d0d1ee74011006248822ae1ebc6fefbb67f813244a6628'
            'a8b2bc7bffae282281c8140a97d3aa9c14da0b136dfe83f850eea9a5f7470427')

build() {
  cd "cloud-custodian-${pkgver}"
  python -m build --wheel --no-isolation
  rm -rf "${srcdir}/venv"
  python -m venv --system-site-packages --without-pip "${srcdir}/venv"
  for wheel in dist/*.whl "${srcdir}/python_dateutil-${_dateutil}-py2.py3-none-any.whl"; do
    "${srcdir}/venv/bin/python" -m installer "${wheel}"
  done
  for shell in bash fish zsh; do
    register-python-argcomplete --shell "${shell}" custodian > "completion.${shell}"
  done
}

check() {
  cd "cloud-custodian-${pkgver}"
  [[ "$("${srcdir}/venv/bin/python" -m c7n.cli version)" == "${pkgver%.0}" ]]
  [[ "$("${srcdir}/venv/bin/python" -m c7n.cli schema aws.sqs.actions.delete)" == *'Action to delete a SQS queue'* ]]
}

package() {
  cd "cloud-custodian-${pkgver}"
  for wheel in dist/*.whl "${srcdir}/python_dateutil-${_dateutil}-py2.py3-none-any.whl"; do
    python -m installer --destdir="${pkgdir}" --prefix="/usr/lib/${pkgname}" "${wheel}"
  done
  sed -i "1s|^#!/usr/s\\?bin/python\$|#!/usr/lib/${pkgname}/bin/python|" "${pkgdir}"/usr/lib/${pkgname}/bin/*
  ln -s /usr/bin/python "${pkgdir}/usr/lib/${pkgname}/bin/python"
  printf 'home = /usr/bin\ninclude-system-site-packages = true\n' > "${pkgdir}/usr/lib/${pkgname}/pyvenv.cfg"
  install -d "${pkgdir}/usr/bin"
  ln -s "/usr/lib/${pkgname}/bin/custodian" "${pkgdir}/usr/bin/custodian"
  install -Dm644 completion.bash "${pkgdir}/usr/share/bash-completion/completions/custodian"
  install -Dm644 completion.fish "${pkgdir}/usr/share/fish/vendor_completions.d/custodian.fish"
  install -Dm644 completion.zsh "${pkgdir}/usr/share/zsh/site-functions/_custodian"
}
