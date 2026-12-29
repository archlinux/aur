# Maintainer: Ordoban <dirk dot langer at vvovgonik dot de>

pkgname=gagnastjori
pkgver=1.1.2
pkgrel=1
pkgdesc='Web-based PostgreSQL administration, built with Perl and Mojolicious'
arch=(any)
url='https://github.com/vvovgonik/Gagnastjori'
license=(AGPL-3.0-or-later)
depends=(
  'perl>=5.40'
  'perl-mojolicious>=9.34'
  'perl-mojo-pg>=4.27'
  'perl-dbd-pg>=3.16'
  'perl-mojo-sqlite>=3.009'
  'perl-cryptx>=0.080'
  'perl-yaml-libyaml>=0.88'
  'perl-crypt-argon2>=0.019'
  'perl-term-readkey>=2.38'
  'perl-locale-po>=0.27'
  'perl-io-tty>=1.12'
  'perl-list-moreutils'
  'util-linux'
  'sqlite'
)
makedepends=(git)
# Without it Mojo::JSON decodes booleans that the tests of 1.1.1 do not accept
checkdepends=('perl-cpanel-json-xs>=4.20')
optdepends=(
  'postgresql-libs: psql for the browser terminal'
  'bubblewrap: sandbox of the browser terminal (required unless sandbox: none)'
  'nginx: TLS-terminating reverse proxy'
)
backup=(etc/gagnastjori/gagnastjori.yml)
install=gagnastjori.install
source=(
  "git+$url.git#tag=v$pkgver"
  gagnastjori.service
  gagnastjori.sysusers
  gagnastjori.tmpfiles
  gagnastjori.sh
)
sha256sums=('SKIP' # git tag; makepkg wants one entry per source
            'c3da1c554a5622523b914020b28ea7601df5da72976760c4d4c7536bb6a65ec2'
            '00a760113f4188c7f684463525d448d23a580b95538f5bc3e4547407ed0f7bf3'
            '3308492ee26035d1c77ae25f22b070932901f78ba3e8aeffc9e99917b4290321'
            '7f3b4938ad2f691cafe7da85fd4c461c10a1106c53f06a1a32a0bac31d6b01fb')

_appdir=/usr/share/gagnastjori
_statedir=/var/lib/gagnastjori

prepare() {
  cd Gagnastjori

  # Packaged configuration: application database and psql history below
  # /var/lib, hypnotoad section switched on (it is the last block of the file)
  sed \
    -e "s|^app_db: data/gagnastjori.db\$|app_db: $_statedir/gagnastjori.db|" \
    -e "s|^#   history_dir: data/psql_history\$|#   history_dir: $_statedir/psql_history|" \
    -e '/^# hypnotoad:$/,$ s/^# //' \
    gagnastjori.yml > "$srcdir/gagnastjori.yml"

  # Fail loudly when the upstream file changed and a substitution missed
  grep -qx "app_db: $_statedir/gagnastjori.db" "$srcdir/gagnastjori.yml"
  grep -qx 'hypnotoad:' "$srcdir/gagnastjori.yml"
  grep -qx '  pid_file: /run/gagnastjori/hypnotoad.pid' "$srcdir/gagnastjori.yml"
}

check() {
  cd Gagnastjori
  # Online tests need a PostgreSQL server (TEST_ONLINE); they skip without one
  env -u TEST_ONLINE -u GAGNASTJORI_MASTER_KEY -u MOJO_CONFIG prove -l t
}

package() {
  cd Gagnastjori

  install -d "$pkgdir$_appdir"
  cp -r --no-preserve=ownership bin lib migrations po public templates "$pkgdir$_appdir/"
  # Perl::Critic policies of the author tests
  rm -r "$pkgdir$_appdir/lib/Perl"
  chmod 755 "$pkgdir$_appdir/bin/gagnastjori"

  install -Dm755 "$srcdir/gagnastjori.sh"       "$pkgdir/usr/bin/gagnastjori"
  install -Dm644 "$srcdir/gagnastjori.yml"      "$pkgdir/etc/gagnastjori/gagnastjori.yml"
  install -Dm644 "$srcdir/gagnastjori.service"  "$pkgdir/usr/lib/systemd/system/gagnastjori.service"
  install -Dm644 "$srcdir/gagnastjori.sysusers" "$pkgdir/usr/lib/sysusers.d/gagnastjori.conf"
  install -Dm644 "$srcdir/gagnastjori.tmpfiles" "$pkgdir/usr/lib/tmpfiles.d/gagnastjori.conf"

  install -Dm644 -t "$pkgdir/usr/share/doc/$pkgname" README.md docs/*.md
}
