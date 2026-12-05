# Maintainer: lucas007 <lucaszhou007@163.com>
# Contributor: lucas007 <lucaszhou007@163.com>

pkgname=media-crawler-git
pkgver=r860.8b33a6e
pkgrel=10
# Upstream NanmiCoder/MediaCrawler was permanently archived on 2026-12-04
# (commit 9fda731 "stop maintenance and archive") and all source code was
# deleted from the public repo, leaving only a README. The author explicitly
# asks that nobody redistribute historical code via public forks, so we do
# NOT follow a fork. This is the last commit reachable on the original repo
# that still contains the full source tree: PR #1010 head, 2026-11-30.
# It is a strict descendant of the previous pin (6b1f169) and changes only
# tools/crawler_util.py + test/test_utils.py, so all arch-* patches still
# apply. Frozen: lilac no longer moves _commit forward (see lilac.yaml).
_commit='8b33a6ee390e655359173f242c00ed0614a5e9bf'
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
backup=('etc/media-crawler/media-crawler.conf')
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
  'arch-cdp-fallback.patch'
  'media-crawler'
  'media-crawler.install'
  'media-crawler-web.service'
  'media-crawler.sysusers'
  'media-crawler.tmpfiles'
  'media-crawler.conf'
)
sha512sums=('SKIP'
            'a08d5647cb06f2ae040244cc431fa5b50c086386d9a51932587e2a470ce56c8ddc790b02c07291b9c19d89fadb6c09a64525b15d78625a0de4415159f75c58cc'
            '7bad3acd06838f536150fb5dfdb21ca1b571b612bcf39dcdd70ee372d613d7fa5b7cd1fc08553af9ccd391a7c91c537a16fc7df3cf2aca97f6a098fe1492fc4b'
            '3217e8f4abb9cc10824d913bc3d9817c1f592dc963becf11b61b03e9825181485c35e2a763504ba6b722d0f0697bcb082615b7b9e71f232a547eb0910c29aff7'
            '685d4532bf99ba4bd616dbb5a778249b80710e69032f21b37435902cd7c69e902f7a083432cd3743f0f0792ce20a4dcd32f5b21bc33d5d503a00d043a381d53c'
            'f092caa2d0eb03b432527e3ac3fb24de0d2fc0688f277f5c0945855b6882423f8e6521f238c4e7d393c26d1a4b808a7f6206f4a4b4770ae3e0802d510c327c33'
            '657da161597fdf457b7ee8c8438f7bad1f00d26b79fcb35bf857af22b51345ddeead828700f4aac158cd483c8fc292190bb26658c164708512eea12a484f3775'
            '6cf55c56fc568f7f9553b1a3c30fe6015055b95633934ee45ec734a7e84c1b41ca8aaad11f43e7eef3bfc3cf9b04b24df6cdcd665091520829901398b18744eb'
            'ab2fd9b759bc473084d0ede60957ae83e4fb6f9a266d725d66d6ab1238fb0aab69b3f9208cf4d4db4859179e016b378c759b5acaba019efef18725c72e4e209e'
            '63bef4ee03a406adbcd66135b96f3b9c91bfa55143939127d63f90d18560269c3b71574f2f1af0869da3c333172391ade65d927eef81794c2b69b503896219ef')

pkgver() {
  cd "$srcdir/mediacrawler"
  printf 'r%s.%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
  cd "$srcdir/mediacrawler"
  patch -p1 -i "$srcdir/arch-paths.patch"
  patch -p1 -i "$srcdir/arch-webui.patch"
  patch -p1 -i "$srcdir/arch-cdp-fallback.patch"
  python -c 'from pathlib import Path; p = Path("webui/package-lock.json"); p.write_text(p.read_text().replace("https://registry.npmmirror.com/", "https://registry.npmjs.org/"))'
  rm -rf .github test tests node_modules
  rm -f .pre-commit-config.yaml package.json package-lock.json pyproject.toml \
    requirements.txt uv.lock
}

build() {
  cd "$srcdir/mediacrawler/webui"
  # registry.npmjs.org TLS connections get reset intermittently here; on
  # failure retry via the npmmirror mirror — the lockfile integrity hashes
  # still verify every tarball either way.
  npm ci || npm ci \
    --registry=https://registry.npmmirror.com \
    --replace-registry-host=always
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
  install -Dm644 "$srcdir/media-crawler-web.service" \
    "$pkgdir/usr/lib/systemd/system/media-crawler-web.service"
  install -Dm644 "$srcdir/media-crawler.sysusers" \
    "$pkgdir/usr/lib/sysusers.d/media-crawler.conf"
  install -Dm644 "$srcdir/media-crawler.tmpfiles" \
    "$pkgdir/usr/lib/tmpfiles.d/media-crawler.conf"
  install -Dm644 "$srcdir/media-crawler.conf" \
    "$pkgdir/etc/media-crawler/media-crawler.conf"
}
