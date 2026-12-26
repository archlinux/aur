# Maintainer: Smoolak <smoolak@gmail.com>

pkgname=python-mecab-ko
pkgver=1.0.3
pkgrel=1
pkgdesc="Python interface to MeCab for Korean morphological analysis"
arch=('x86_64')
url="https://github.com/NoUnique/pymecab-ko"
license=('BSD-3-Clause')
depends=(python mecab python-mecab-ko-dic glibc libstdc++ libgcc)
makedepends=(python-build python-installer python-setuptools python-setuptools-scm python-wheel swig)
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('8c387f693b6b480a6374882eb3efc6b191599aedff579954159475853a79892f')

build() {
    cd "pymecab-ko-$pkgver"
    SETUPTOOLS_SCM_PRETEND_VERSION="$pkgver" python -m build --wheel --no-isolation
}

check() {
    cd "pymecab-ko-$pkgver"
    python -m installer --destdir="$srcdir/check" dist/*.whl
    local site=$(python -c 'import sysconfig; print(sysconfig.get_path("platlib"))')
    export PYTHONPATH="$srcdir/check$site"
    # The original tests target a different precompiled dictionary. With the
    # indexed 20180720 CSVs, verify all examples independently against the CLI.
    python -P - <<'PY'
import subprocess, sys, unittest
import mecab_ko_dic as dic
sys.path.insert(0, "test")
import test_basic
if dic.VERSION == "2.1.1-20180720":
    cases = []
    for sentence, expected in test_basic.SENTENCES:
        words = " ".join(expected).replace("정형외과", "정형 외과").replace("ㅎ ㅎ", "ㅎㅎ").split()
        output = subprocess.check_output(
            ["mecab", "-r", dic.mecabrc, "-d", dic.DICDIR],
            input=sentence + "\n", text=True)
        assert output.splitlines()[-1] == "EOS"
        assert [x.split("\t")[0] for x in output.splitlines()[:-1]] == words
        cases.append((sentence, words))
    test_basic.SENTENCES = tuple(cases)
suite = unittest.defaultTestLoader.discover("test", pattern="test*.py")
result = unittest.TextTestRunner(verbosity=2).run(suite)
assert result.testsRun and result.wasSuccessful() and not result.skipped
PY
}

package() {
    cd "pymecab-ko-$pkgver"
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm644 BSD COPYING -t "$pkgdir/usr/share/licenses/$pkgname"
}
