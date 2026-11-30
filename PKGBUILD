# Maintainer: lucas007 <lucaszhou007@163.com>
# Contributor: lucas007 <lucaszhou007@163.com>

pkgname=media-crawler-git
pkgver=r859.6b1f169
pkgrel=2
# Commit pinned for reproducible builds; lilac moves it forward via
# pre_build_script (see lilac.yaml). Source of truth: upstream main branch.
_commit='6b1f1693af27026be53044c6f091859c158e7c7b'
pkgdesc='Multi-platform social media crawler with a web interface, for non-commercial learning'
arch=('any')
url='https://github.com/NanmiCoder/MediaCrawler'
license=('LicenseRef-NonCommercialLearning-1.1')
depends=(
  'bash'
  'python>=3.11'
  'python-aiofiles'
  'python-aiomysql'
  'python-aiosqlite'
  'python-alembic'
  'python-asyncpg'
  'python-cryptography'
  'python-fastapi'
  'python-httpx'
  'python-pyhumps'
  'python-jieba'
  'python-matplotlib'
  'python-motor'
  'python-numpy'
  'python-opencv'
  'python-openpyxl'
  'python-pandas'
  'python-parsel'
  'python-pillow'
  'python-playwright'
  'python-pycryptodome'
  'python-pydantic'
  'python-pyexecjs'
  'python-redis'
  'python-requests'
  'python-sqlalchemy'
  'python-tenacity'
  'python-typer'
  'python-typing_extensions'
  'python-websockets'
  'python-wordcloud'
  'python-xhshow'
  'uvicorn'
  'nodejs'
)
makedepends=('git' 'npm')
install='media-crawler.install'
optdepends=(
  'chromium: browser required by the default CDP configuration'
  'ffmpeg: merge high-quality Bilibili DASH audio and video streams'
  'valkey: optional Valkey cache (Redis-compatible)'
)
source=(
  "mediacrawler::git+https://github.com/NanmiCoder/MediaCrawler.git#commit=$_commit"
  'arch-paths.patch'
  'arch-webui.patch'
  'media-crawler'
  'media-crawler.install'
)
sha512sums=('SKIP'
            'a08d5647cb06f2ae040244cc431fa5b50c086386d9a51932587e2a470ce56c8ddc790b02c07291b9c19d89fadb6c09a64525b15d78625a0de4415159f75c58cc'
            '9a8ed3f9e437835f2b8b10e19dd4038ebbaf9d5f7b1d07c6b9b673e34f86320c930730a19e09c48997de003147522571697be2a749b2c88b3d8d267c9ae69ff0'
            '685d4532bf99ba4bd616dbb5a778249b80710e69032f21b37435902cd7c69e902f7a083432cd3743f0f0792ce20a4dcd32f5b21bc33d5d503a00d043a381d53c'
            '21ae061ac5b6f04f4812b569a1a41ce8cea4f6c470691c4dedf74115b5a903047a73da1f5ee547fbd7ebfe30fd7ddf235be784d494dd172476608fcf95ae1663')

pkgver() {
  cd "$srcdir/mediacrawler"
  printf 'r%s.%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
  cd "$srcdir/mediacrawler"
  patch -p1 -i "$srcdir/arch-paths.patch"
  patch -p1 -i "$srcdir/arch-webui.patch"
  python -c 'from pathlib import Path; p = Path("webui/package-lock.json"); p.write_text(p.read_text().replace("https://registry.npmmirror.com/", "https://registry.npmjs.org/"))'
  rm -rf .github test tests node_modules
  rm -f .pre-commit-config.yaml package.json package-lock.json pyproject.toml \
    requirements.txt uv.lock
}

build() {
  cd "$srcdir/mediacrawler/webui"
  npm ci
  npm run build
}

package() {
  cd "$srcdir/mediacrawler"
  install -dm755 "$pkgdir/opt/$pkgname"
  local _dir _file
  for _dir in api base cache cmd_arg config constant database libs media_downloader \
      media_platform model proxy store tools; do
    cp -a "$_dir" "$pkgdir/opt/$pkgname/"
  done
  for _file in .env.example LICENSE README.md README_en.md README_es.md \
      main.py recv_sms.py var.py; do
    install -m644 "$_file" "$pkgdir/opt/$pkgname/$_file"
  done
  install -dm755 "$pkgdir/opt/$pkgname/docs"
  install -Dm644 "$srcdir/mediacrawler/docs/hit_stopwords.txt" \
    "$pkgdir/opt/$pkgname/docs/hit_stopwords.txt"
  install -Dm644 "$srcdir/mediacrawler/docs/STZHONGS.TTF" \
    "$pkgdir/opt/$pkgname/docs/STZHONGS.TTF"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm755 "$srcdir/media-crawler" "$pkgdir/usr/bin/media-crawler"
  ln -s media-crawler "$pkgdir/usr/bin/media-crawler-webui"
}
