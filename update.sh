#!/usr/bin/env bash
# Update script for epixnet-bin AUR package
# Fetches latest release with an x86_64 AppImage and resolves its sha256 checksum
set -euo pipefail

DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$DIR"

curl_args=(-fsSL -H "Accept: application/vnd.github+json")
if [[ -n "${GITHUB_TOKEN:-}" ]]; then
  curl_args+=(-H "Authorization: Bearer ${GITHUB_TOKEN}")
fi

echo "==> Consultando la última versión en GitHub..."
releases_json=$(curl "${curl_args[@]}" "https://api.github.com/repos/EpixZone/EpixNet/releases?per_page=20")

parsed_release=$(printf '%s' "$releases_json" | python3 -c '
import json
import sys

try:
    releases = json.load(sys.stdin)
except json.JSONDecodeError as exc:
    print(f"Error: Respuesta JSON inválida de GitHub API: {exc}", file=sys.stderr)
    sys.exit(1)

if not isinstance(releases, list):
    msg = releases.get("message", "respuesta inesperada") if isinstance(releases, dict) else str(releases)
    print(f"Error: GitHub API devolvió un error: {msg}", file=sys.stderr)
    sys.exit(1)

skipped = []
for rel in releases:
    if rel.get("draft") or rel.get("prerelease"):
        continue

    tag = rel.get("tag_name") or ""
    version = tag[1:] if tag.startswith("v") else tag
    expected_name = f"EpixNet-{version}-x86_64.AppImage"
    assets = rel.get("assets") or []

    appimage = None
    sums_url = ""
    if tag == f"v{version}":
        for asset in assets:
            name = asset.get("name") or ""
            if name == expected_name:
                appimage = asset
            elif name == "SHA256SUMS":
                sums_url = asset.get("browser_download_url") or ""

    if appimage is None:
        if tag:
            skipped.append(tag)
        continue

    appimage_url = appimage.get("browser_download_url") or ""
    raw_digest = appimage.get("digest") or ""
    if raw_digest.startswith("sha256:"):
        digest = raw_digest[7:].lower()
    else:
        digest = raw_digest.lower()

    skipped_str = ", ".join(skipped)
    print("\x1f".join([tag, version, expected_name, appimage_url, digest, sums_url, skipped_str]) + "\x1fEND")
    sys.exit(0)

if skipped:
    print(
        f"Error: Ninguna de las releases recientes tiene AppImage x86_64 (omitidas: {chr(44).join(skipped)}).",
        file=sys.stderr,
    )
else:
    print("Error: No se encontró ninguna release válida con AppImage x86_64.", file=sys.stderr)
sys.exit(1)
')

IFS=$'\x1f' read -r tag version appimage_name appimage_url appimage_digest sums_url skipped_tags _sentinel <<< "$parsed_release"

current_version=$(grep -E '^pkgver=' PKGBUILD | head -n1 | cut -d'=' -f2 | tr -d " '\"")
current_sha256=$(grep -E '^sha256sums_x86_64=' PKGBUILD | head -n1 | sed -E "s/^sha256sums_x86_64=\(['\"]?([^'\"]*)['\"]?\).*/\1/" || true)

if [[ -n "$skipped_tags" ]]; then
  echo "  -> Aviso: Releases sin AppImage x86_64 (build pendiente o fallido), omitidas: ${skipped_tags}"
fi

echo "  -> Versión actual en PKGBUILD: $current_version"
echo "  -> Última versión disponible:  $version"

if command -v vercmp >/dev/null 2>&1; then
  if (( $(vercmp "$current_version" "$version") > 0 )); then
    echo "==> PKGBUILD ($current_version) es más reciente que la última release con AppImage ($version). No hay cambios."
    exit 0
  fi
fi

sha256=""
appimage_digest="${appimage_digest,,}"
if [[ ! "$appimage_digest" =~ ^[0-9a-f]{64}$ ]]; then
  appimage_digest=""
fi

# Nivel 1: SHA256SUMS oficial de la release
if [[ -n "$sums_url" ]]; then
  echo "==> Obteniendo suma SHA256 desde: $sums_url"
  sums_content=$(curl "${curl_args[@]}" "$sums_url" || true)
  if [[ -n "$sums_content" ]]; then
    sha256=$(printf '%s\n' "$sums_content" | tr -d '\r' | awk -v file="$appimage_name" '
      {
        name = $2
        sub(/^(\*|\.\/)/, "", name)
        if (name == file) { print tolower($1); exit }
      }
    ')
  fi

  if [[ ! "$sha256" =~ ^[0-9a-f]{64}$ ]]; then
    echo "  -> Aviso: SHA256SUMS no contiene una entrada válida para ${appimage_name}."
    sha256=""
  elif [[ -n "$appimage_digest" && "$sha256" != "$appimage_digest" ]]; then
    echo "Error: Discrepancia de SHA256 para ${appimage_name}: SHA256SUMS (${sha256}) != digest de GitHub (${appimage_digest})." >&2
    exit 1
  fi
fi

# Nivel 2: Digest SHA256 reportado por la API de GitHub
if [[ -z "$sha256" && -n "$appimage_digest" ]]; then
  echo "==> SHA256SUMS no disponible; usando digest SHA256 de la API de GitHub..."
  sha256="$appimage_digest"
fi

# Nivel 3: Descargar AppImage y calcular sha256sum
if [[ -z "$sha256" ]]; then
  if [[ -z "$appimage_url" ]]; then
    echo "Error: No se encontró URL de descarga para ${appimage_name}." >&2
    exit 1
  fi
  echo "==> SHA256SUMS y digest no disponibles; descargando ${appimage_name} para calcular SHA256..."
  sha256=$(curl "${curl_args[@]}" "$appimage_url" | sha256sum | awk '{print $1}')
fi

if [[ ! "$sha256" =~ ^[0-9a-f]{64}$ ]]; then
  echo "Error: No se pudo obtener una suma SHA256 válida para ${appimage_name}." >&2
  exit 1
fi

echo "  -> SHA256: $sha256"

if [[ "$current_version" == "$version" && "$current_sha256" == "$sha256" ]]; then
  echo "==> PKGBUILD ya está en la versión ${version} con la misma suma SHA256. No hay cambios."
  exit 0
fi

# Actualizar PKGBUILD
if [[ "$current_version" != "$version" ]]; then
  sed -i -E "s/^pkgver=.*/pkgver=${version}/" PKGBUILD
  sed -i -E "s/^pkgrel=.*/pkgrel=1/" PKGBUILD
else
  echo "  -> Aviso: El checksum SHA256 cambió para la misma versión ${version}; manteniendo pkgrel actual."
fi
sed -i -E "s/^sha256sums_x86_64=\('.*'\)/sha256sums_x86_64=('${sha256}')/" PKGBUILD

# Regenerar .SRCINFO
echo "==> Regenerando .SRCINFO..."
makepkg --printsrcinfo > .SRCINFO

echo "==> ¡Listo! PKGBUILD y .SRCINFO actualizados a ${version}."
echo "    Puedes verificar con 'git status' y publicar con:"
echo "    git commit -am \"Update to v${version}\" && git push"
