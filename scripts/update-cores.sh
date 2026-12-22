#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "$0")/.." && pwd)"
ASSET_DIR="$ROOT_DIR/.release-assets"
TMP_DIR="$(mktemp -d)"
trap 'rm -rf "$TMP_DIR"' EXIT
mkdir -p "$ASSET_DIR"

api_get() {
    curl -fsSL \
        -H "Authorization: Bearer ${GH_TOKEN:?GH_TOKEN is required}" \
        -H "Accept: application/vnd.github+json" \
        -H "User-Agent: smart-pao-home-dns-cores" \
        "$1"
}

# --- SmartDNS ---
SD_API="$(api_get https://api.github.com/repos/pymumu/smartdns/releases/latest)"
SD_TAG="$(jq -r '.tag_name' <<<"$SD_API")"
SD_URL="$(jq -r '.assets[] | select(.name=="smartdns-x86_64") | .browser_download_url' <<<"$SD_API")"
if [ -z "$SD_TAG" ] || [ "$SD_TAG" = "null" ] || [ -z "$SD_URL" ]; then
    echo "SmartDNS upstream release is missing expected asset smartdns-x86_64" >&2
    exit 1
fi
curl -fsSL "$SD_URL" -o "$TMP_DIR/smartdns"
chmod 755 "$TMP_DIR/smartdns"
file "$TMP_DIR/smartdns" | grep -q 'ELF 64-bit.*x86-64'
SD_VERSION="$("$TMP_DIR/smartdns" -v 2>&1 | head -1 | tr -d '\r')"
if [ -z "$SD_VERSION" ]; then
    echo "SmartDNS version check failed" >&2
    exit 1
fi

# --- MosDNS ---
MOS_API="$(api_get https://api.github.com/repos/IrineSistiana/mosdns/releases/latest)"
MOS_TAG="$(jq -r '.tag_name' <<<"$MOS_API")"
MOS_URL="$(jq -r '.assets[] | select(.name=="mosdns-linux-amd64.zip") | .browser_download_url' <<<"$MOS_API")"
if [ -z "$MOS_TAG" ] || [ "$MOS_TAG" = "null" ] || [ -z "$MOS_URL" ]; then
    echo "MosDNS upstream release is missing expected asset mosdns-linux-amd64.zip" >&2
    exit 1
fi
curl -fsSL "$MOS_URL" -o "$TMP_DIR/mosdns.zip"
unzip -o -q "$TMP_DIR/mosdns.zip" -d "$TMP_DIR/mosdns"
if [ ! -f "$TMP_DIR/mosdns/mosdns" ]; then
    echo "MosDNS zip does not contain mosdns binary" >&2
    exit 1
fi
cp "$TMP_DIR/mosdns/mosdns" "$TMP_DIR/mosdns-bin"
chmod 755 "$TMP_DIR/mosdns-bin"
file "$TMP_DIR/mosdns-bin" | grep -q 'ELF 64-bit.*x86-64'
MOS_VERSION="$("$TMP_DIR/mosdns-bin" version 2>&1 | head -1 | tr -d '\r')"
if [ -z "$MOS_VERSION" ]; then
    echo "MosDNS version check failed" >&2
    exit 1
fi

cp "$TMP_DIR/smartdns" "$ASSET_DIR/smartdns"
cp "$TMP_DIR/mosdns-bin" "$ASSET_DIR/mosdns"
SD_SHA="$(sha256sum "$ASSET_DIR/smartdns" | awk '{print $1}')"
MOS_SHA="$(sha256sum "$ASSET_DIR/mosdns" | awk '{print $1}')"
SD_SIZE="$(stat -c%s "$ASSET_DIR/smartdns")"
MOS_SIZE="$(stat -c%s "$ASSET_DIR/mosdns")"
NOW="$(date -u +%Y-%m-%dT%H:%M:%SZ)"
BASE_URL="https://github.com/yousalovehanser/smart-pao-home-dns-cores/releases/download/cores-latest"

if [ ! -f "$ROOT_DIR/manifest.json" ]; then
    echo "manifest.json is required and must contain the custom agh entry" >&2
    exit 1
fi
jq \
    --arg now "$NOW" \
    --arg base "$BASE_URL" \
    --arg sd_tag "$SD_TAG" --arg sd_ver "$SD_VERSION" --arg sd_sha "$SD_SHA" --argjson sd_size "$SD_SIZE" \
    --arg mos_tag "$MOS_TAG" --arg mos_ver "$MOS_VERSION" --arg mos_sha "$MOS_SHA" --argjson mos_size "$MOS_SIZE" \
    '
    .schema = 1
    | .release_tag = "cores-latest"
    | .generated_at = $now
    | .cores.smartdns = {
        "name": "SmartDNS",
        "asset": "smartdns",
        "tag": $sd_tag,
        "version": $sd_ver,
        "sha256": $sd_sha,
        "size": $sd_size,
        "url": ($base + "/smartdns"),
        "source": "pymumu/smartdns",
        "custom": false
      }
    | .cores.mosdns = {
        "name": "MosDNS",
        "asset": "mosdns",
        "tag": $mos_tag,
        "version": $mos_ver,
        "sha256": $mos_sha,
        "size": $mos_size,
        "url": ($base + "/mosdns"),
        "source": "IrineSistiana/mosdns",
        "custom": false
      }
    ' "$ROOT_DIR/manifest.json" > "$TMP_DIR/manifest.json"
mv "$TMP_DIR/manifest.json" "$ROOT_DIR/manifest.json"
cp "$ROOT_DIR/manifest.json" "$ASSET_DIR/manifest.json"

echo "SmartDNS: $SD_TAG / $SD_VERSION / $SD_SHA"
echo "MosDNS:   $MOS_TAG / $MOS_VERSION / $MOS_SHA"
