#!/usr/bin/env bash
# makepkg download agent for bmd://<downloadId> sources: asks Blackmagic's
# API for a short-lived download link (as the website's Studio download button
# does, no registration data needed), then fetches it.
# BMD_COUNTRY (default: us) sets the country code sent with the request.

set -euo pipefail

die() {
  printf '%s: %s\n' "${0##*/}" "$*" >&2
  exit 1
}

(( $# == 2 )) || die "usage: ${0##*/} bmd://<downloadId> <output file>"

src=$1
out=$2
id=${src#bmd://}
id=${id%%/*}
country=${BMD_COUNTRY:-us}

[[ ${id} =~ ^[0-9a-f]{32}$ ]] || die "invalid Blackmagic download id: '${id}'"
[[ ${country} =~ ^[a-z]{2}$ ]] || die "BMD_COUNTRY must be a two-letter lowercase code, got '${country}'"

# makepkg passes "<file name>.part" as the output.
expected=${out##*/}
expected=${expected%.part}

# The API answers 400 to curl's default User-Agent.
ua='makepkg davinci-resolve-studio-aacfix'

link=$(/usr/bin/curl -qgsS -f --retry 3 --retry-delay 3 -A "${ua}" \
  -H 'Accept: application/json, text/plain, */*' \
  -H 'Content-Type: application/json;charset=UTF-8' \
  -H 'Origin: https://www.blackmagicdesign.com' \
  -H 'Referer: https://www.blackmagicdesign.com/support/family/davinci-resolve-and-fusion' \
  --data-raw "{\"country\":\"${country}\",\"origin\":\"www.blackmagicdesign.com\"}" \
  "https://www.blackmagicdesign.com/api/register/${country}/download/${id}") \
  || die "Blackmagic's download API refused download id ${id}"

# The API answers with the bare URL; tolerate quotes and newlines.
link=${link//$'\r'/}
link=${link//$'\n'/}
link=${link#\"}
link=${link%\"}

[[ ${link} =~ ^https://([A-Za-z0-9-]+\.)*blackmagicdesign\.com/ ]] \
  || die "unexpected answer from Blackmagic's download API (not a blackmagicdesign.com link)"

path=${link%%\?*}
name=${path##*/}
[[ ${name} == "${expected}" ]] \
  || die "download id ${id} points to ${name}, not ${expected}: update _downloadid in the PKGBUILD"

host=${link#https://}
host=${host%%/*}
printf '  -> %s (from %s)\n' "${name}" "${host}" >&2

# Same options as makepkg's default https agent (-C - resumes a .part).
exec /usr/bin/curl -qgb "" -fLC - --retry 3 --retry-delay 3 -A "${ua}" -o "${out}" "${link}"
