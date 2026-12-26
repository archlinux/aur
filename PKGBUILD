# Maintainer: Smoolak <smoolak@gmail.com>

pkgname=python-mecab-ko-dic
pkgver=1.0.0
pkgrel=1
pkgdesc="Korean morphological dictionary for Python MeCab tokenizers"
arch=('x86_64')
url="https://github.com/LuminosoInsight/mecab-ko-dic"
license=('Apache-2.0')
depends=(python)
makedepends=(mecab python-build python-installer python-setuptools python-wheel)
_commit=fd2f1966b9ad8a813b5fcc5c083c7cf7935a6671
_dicver=2.1.1-20180720
source=("$pkgname-$_commit.tar.gz::$url/archive/$_commit.tar.gz"
        "mecab-ko-dic-$_dicver.tar.gz::https://github.com/lindera/mecab-ko-dic/archive/refs/tags/$_dicver.tar.gz")
sha256sums=('9254744e780787d154c372e27cdb8c116d9df11ae7f509f327a39cb58fd79c38'
            '702ced21c6167e9d9aebc674ab5ee54af58d4443975f2940d37d0567c020591a')

prepare() {
    # Replace the entire precompiled dictionary with freshly indexed CSV data.
    rm -rf "mecab-ko-dic-$_commit/mecab_ko_dic/dicdir"
    mkdir "mecab-ko-dic-$_commit/mecab_ko_dic/dicdir"
}

build() {
    local out="$srcdir/mecab-ko-dic-$_commit/mecab_ko_dic/dicdir"
    cd "mecab-ko-dic-$_dicver"
    /usr/lib/mecab/mecab-dict-index -d . -o "$out" -f UTF-8 -t UTF-8
    cp left-id.def right-id.def rewrite.def pos-id.def dicrc COPYING "$out"
    touch "$out/mecabrc"
    echo "$_dicver" > "$out/version"
    cd "$srcdir/mecab-ko-dic-$_commit"
    python -m build --wheel --no-isolation
}

check() {
    local dir="$srcdir/mecab-ko-dic-$_commit/mecab_ko_dic/dicdir"
    echo '한국어' | mecab -r "$dir/mecabrc" -d "$dir" | grep -q 'NN'
}

package() {
    cd "mecab-ko-dic-$_commit"
    python -m installer --destdir="$pkgdir" dist/*.whl
}
