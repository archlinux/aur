# Maintainer: Smoolak <smoolak@gmail.com>

pkgname=python-pymicro-wakeword
pkgdesc='Streaming microWakeWord detection'
pkgver=2.5.0
pkgrel=1
url=https://github.com/OHF-Voice/pymicro-wakeword
arch=(any)
license=(Apache-2.0)
checkdepends=(python-pytest)
makedepends=(python-build python-installer python-wheel python-setuptools)
depends=(python python-numpy python-tensorflow 'python-pymicro-features>=2' 'python-pymicro-features<3')
source=('python-pymicro-wakeword-2.5.0.tar.gz::https://github.com/OHF-Voice/pymicro-wakeword/archive/refs/tags/v2.5.0.tar.gz'
        'tensorflow_backend.py')
sha256sums=('dc6d3b79bb580603b8ef7d10dcae7ebdd337976077e6edc84151fe10c40db4ed'
            '60eef4d05ae609c3b65c9b7ebe60376f1421349f5d2f0b38866a472c0dbb6c2c')

prepare() {
  mv pymicro-wakeword-2.5.0 source
  # Use the current public TensorFlow interpreter. Do not ship the upstream
  # platform-specific prebuilt TensorFlow Lite libraries.
  rm -rf source/lib source/pymicro_wakeword/lib
  install -m644 tensorflow_backend.py source/pymicro_wakeword/_tensorflow_backend.py
  python - <<'PY'
from pathlib import Path
module=Path('source/pymicro_wakeword')
p=module/'wakeword.py';s=p.read_text();anchor='        self.libtensorflowlite_c_path = Path(libtensorflowlite_c_path).resolve()'
assert anchor in s
s=s.replace(anchor,"""        if str(libtensorflowlite_c_path) == 'system-tensorflow-python':
            from ._tensorflow_backend import TensorFlowBackend
            self.libtensorflowlite_c_path = libtensorflowlite_c_path
            self.lib = TensorFlowBackend()
            return
"""+anchor)
p.write_text(s)
if module.name=='pymicro_wakeword':
 p=module/'microwakeword.py';s=p.read_text();start=s.index('        if libtensorflowlite_c_path is None:');end=s.index('        return MicroWakeWord(',start)
 s=s[:start]+"        if libtensorflowlite_c_path is None:\n            libtensorflowlite_c_path = 'system-tensorflow-python'\n\n"+s[end:];p.write_text(s)
else:
 p=module/'openwakeword.py';s=p.read_text();start=s.index('def _find_tensorflowlite_c()');assert s[start:].count('\ndef ')==0
 s=s[:start]+"def _find_tensorflowlite_c() -> str:\n    return 'system-tensorflow-python'\n";p.write_text(s)
PY
}
build() {
  cd source
  python -m build --wheel --no-isolation
}
check() {
  python -m venv --system-site-packages --without-pip "$srcdir/check-env"
  "$srcdir/check-env/bin/python" -m installer source/dist/*.whl
  "$srcdir/check-env/bin/python" -I -m pytest --import-mode=importlib -v source/tests --junitxml="$srcdir/pytest-results.xml"
}
package() {
  cd source
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  for model in okay_nabu hey_jarvis; do
    install -Dm644 "tests/$model/1.wav" "$pkgdir/usr/share/doc/$pkgname/examples/$model.wav"
  done
}
