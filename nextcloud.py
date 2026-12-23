#!/usr/bin/env python3
"""Shared Nextcloud code. Credentials come from GNOME Online Accounts."""
import base64
import json
import os
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

TITLE = "Nextcloud"


class ShareError(Exception):
    pass


def notify(message, error=False):
    print(message, file=sys.stderr)
    cmd = ["notify-send", "-a", TITLE]
    if error:
        cmd += ["-u", "critical"]
    try:
        subprocess.run(cmd + [TITLE, message], check=False)
    except FileNotFoundError:
        pass


def split_dav(uri):
    u = urllib.parse.urlsplit(uri)
    if u.scheme not in ("davs", "https"):
        return None
    path = urllib.parse.unquote(u.path).rstrip("/")
    return (u.hostname, u.port or 443), u.username, path


def locate(item_uri, account_uri, identity):
    """Return (server base URL, path inside Nextcloud), or None if no match."""
    item, acct = split_dav(item_uri), split_dav(account_uri)
    if not item or not acct or item[0] != acct[0]:
        return None
    if item[1] and urllib.parse.unquote(item[1]) != identity:
        return None
    path = item[2]
    if not (path + "/").startswith(acct[2] + "/"):
        return None

    prefix, marker, rest = path.partition("/remote.php/")
    if not marker:
        return None
    parts = rest.split("/")
    if parts[0] == "webdav":
        inner = parts[1:]
    elif parts[:2] == ["dav", "files"] and len(parts) > 2:
        inner = parts[3:]
    else:
        return None

    netloc = urllib.parse.urlsplit(account_uri).netloc.rpartition("@")[2]
    base = "https://" + netloc + urllib.parse.quote(prefix)
    return base, "/" + "/".join(inner)


def find_account(file_path):
    import gi
    gi.require_version("Goa", "1.0")
    from gi.repository import Gio, Goa

    # GIO turns the FUSE path (/run/user/UID/gvfs/...) back into davs://...
    uri = Gio.File.new_for_path(file_path).get_uri()

    for obj in Goa.Client.new_sync(None).get_accounts():
        files, auth = obj.get_files(), obj.get_password_based()
        if not files or not auth:
            continue
        identity = obj.get_account().props.identity
        found = locate(uri, files.props.uri, identity)
        if found:
            # PyGObject may return just the password, or (ok, password)
            result = auth.call_get_password_sync("password", None)
            password = result if isinstance(result, str) else result[-1]
            if not password:
                raise ShareError("Could not read the password from Online Accounts.")
            return found[0], found[1], identity, password
    raise ShareError("Not inside a Nextcloud folder from Online Accounts.")


class NoRedirect(urllib.request.HTTPRedirectHandler):
    """Never forward the Authorization header somewhere else."""
    def redirect_request(self, *args, **kwargs):
        return None


def send(url, user, password, method="GET", data=None, headers=None):
    token = base64.b64encode(f"{user}:{password}".encode()).decode()
    request = urllib.request.Request(
        url, data=data, method=method,
        headers={"Authorization": "Basic " + token, **(headers or {})},
    )
    try:
        with urllib.request.build_opener(NoRedirect).open(request, timeout=30) as r:
            return r.read()
    except urllib.error.HTTPError as e:
        try:
            detail = json.load(e)["ocs"]["meta"]["message"]
        except (ValueError, KeyError, TypeError):
            detail = e.reason
        raise ShareError(f"Server said {e.code}: {detail}") from None


def ocs(base, user, password, suffix="", method="GET", data=None, **query):
    query["format"] = "json"
    url = (f"{base}/ocs/v2.php/apps/files_sharing/api/v1/shares{suffix}?"
           + urllib.parse.urlencode(query))
    body = urllib.parse.urlencode(data).encode() if data else None
    reply = send(url, user, password, method, body, {"OCS-APIRequest": "true"})
    return json.loads(reply)["ocs"]["data"]


def public_links(account, remote):
    return [s for s in ocs(*account, path=remote) if s.get("share_type") == 3]


def internal_url(account, remote):
    base, user, password = account
    body = (b'<d:propfind xmlns:d="DAV:" xmlns:oc="http://owncloud.org/ns">'
            b'<d:prop><oc:fileid/></d:prop></d:propfind>')
    reply = send(f"{base}/remote.php/webdav{urllib.parse.quote(remote)}",
                 user, password, "PROPFIND", body,
                 {"Depth": "0", "Content-Type": "application/xml"})
    node = ET.fromstring(reply).find(".//{http://owncloud.org/ns}fileid")
    if node is None or not node.text:
        raise ShareError("The server returned no file ID.")
    return f"{base}/index.php/f/{node.text}"
