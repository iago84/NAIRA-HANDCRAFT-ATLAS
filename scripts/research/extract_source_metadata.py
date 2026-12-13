"""Extract public page metadata into a review candidate; never auto-publish content."""
from __future__ import annotations
import argparse
import html
import ipaddress
import json
import re
import socket
import time
import urllib.error
import urllib.parse
import urllib.request
import urllib.robotparser
from html.parser import HTMLParser
from pathlib import Path
from typing import Any

USER_AGENT = "NAIRA-Handcraft-Atlas-ResearchBot/1.0 (+https://github.com/iago84/NAIRA-HANDCRAFT-ATLAS; metadata-only)"
MAX_BYTES = 1_500_000
TIMEOUT = 12

def validate_public_url(value: str) -> str:
    parsed = urllib.parse.urlparse(value.strip())
    if parsed.scheme != "https" or not parsed.hostname or parsed.username or parsed.password:
        raise ValueError("Only public HTTPS URLs without embedded credentials are accepted.")
    host = parsed.hostname.lower().rstrip(".")
    if host in {"localhost", "localhost.localdomain"} or host.endswith((".local", ".internal", ".localhost")):
        raise ValueError("Local and internal hostnames are not allowed.")
    try:
        ip = ipaddress.ip_address(host)
        if not ip.is_global:
            raise ValueError("Non-public IP addresses are not allowed.")
    except ValueError as exc:
        if "does not appear" not in str(exc):
            raise
        try:
            addresses = socket.getaddrinfo(host, parsed.port or 443, type=socket.SOCK_STREAM)
        except OSError as dns_error:
            raise ValueError(f"Unable to resolve public host: {dns_error}") from dns_error
        for address in addresses:
            if not ipaddress.ip_address(address[4][0]).is_global:
                raise ValueError("Host resolves to a non-public IP address.")
    return urllib.parse.urlunparse(parsed._replace(fragment=""))

class SafeRedirectHandler(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        validate_public_url(newurl)
        return super().redirect_request(req, fp, code, msg, headers, newurl)

def safe_open(request: urllib.request.Request, timeout: int = TIMEOUT):
    opener = urllib.request.build_opener(SafeRedirectHandler())
    return opener.open(request, timeout=timeout)

class MetadataParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.meta: dict[str, str] = {}
        self.canonical = ""
        self.title_parts: list[str] = []
        self.in_title = False
    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attrs = dict(attrs)
        if tag.lower() == "meta":
            key = (attrs.get("property") or attrs.get("name") or "").strip().lower()
            content = (attrs.get("content") or "").strip()
            if key and content:
                self.meta.setdefault(key, html.unescape(content))
        elif tag.lower() == "link" and "canonical" in (attrs.get("rel") or "").lower().split():
            self.canonical = attrs.get("href") or ""
        elif tag.lower() == "title":
            self.in_title = True
    def handle_endtag(self, tag: str) -> None:
        if tag.lower() == "title":
            self.in_title = False
    def handle_data(self, data: str) -> None:
        if self.in_title and data.strip():
            self.title_parts.append(data.strip())

def parse_html_metadata(document: str, page_url: str) -> dict[str, str]:
    parser = MetadataParser()
    parser.feed(document)
    meta = parser.meta
    title = meta.get("og:title") or meta.get("twitter:title") or " ".join(parser.title_parts)
    creator = meta.get("article:author") or meta.get("author") or meta.get("og:site_name") or urllib.parse.urlparse(page_url).hostname or "Unknown"
    canonical = urllib.parse.urljoin(page_url, parser.canonical) if parser.canonical else page_url
    description = meta.get("og:description") or meta.get("description") or meta.get("twitter:description", "")
    return {"title": html.unescape(title).strip(), "creator": html.unescape(creator).strip(), "canonical_url": canonical, "description": html.unescape(description).strip()}

def youtube_oembed(url: str) -> dict[str, Any] | None:
    host = urllib.parse.urlparse(url).hostname or ""
    if not (host == "youtu.be" or host == "youtube.com" or host.endswith(".youtube.com")):
        return None
    endpoint = "https://www.youtube.com/oembed?" + urllib.parse.urlencode({"url": url, "format": "json"})
    request = urllib.request.Request(endpoint, headers={"User-Agent": USER_AGENT, "Accept": "application/json"})
    with safe_open(request, timeout=TIMEOUT) as response:
        payload = json.loads(response.read(MAX_BYTES).decode("utf-8"))
    return {"title": payload.get("title", ""), "creator": payload.get("author_name", ""), "thumbnail_url": payload.get("thumbnail_url", ""), "canonical_url": url}

def check_robots(url: str) -> bool:
    parsed = urllib.parse.urlparse(url)
    robots_url = urllib.parse.urlunparse((parsed.scheme, parsed.netloc, "/robots.txt", "", "", ""))
    parser = urllib.robotparser.RobotFileParser()
    parser.set_url(robots_url)
    try:
        request = urllib.request.Request(robots_url, headers={"User-Agent": USER_AGENT})
        with urllib.request.urlopen(request, timeout=TIMEOUT) as response:
            parser.parse(response.read(200_000).decode("utf-8", errors="replace").splitlines())
        return parser.can_fetch(USER_AGENT, url)
    except urllib.error.HTTPError as exc:
        if exc.code in (401, 403):
            return False
        return True
    except (urllib.error.URLError, TimeoutError, OSError):
        return False

def extract_candidate(url: str, discipline: str = "unspecified") -> dict[str, Any]:
    safe_url = validate_public_url(url)
    parsed = urllib.parse.urlparse(safe_url)
    host = (parsed.hostname or "").lower()
    is_youtube = host in {"youtube.com", "youtu.be"} or host.endswith(".youtube.com")
    is_pinterest = host == "pinterest.com" or host.endswith(".pinterest.com")
    platform = "youtube" if is_youtube else "pinterest" if is_pinterest else "web"
    if platform == "youtube":
        try:
            metadata = youtube_oembed(safe_url)
        except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError, ValueError, json.JSONDecodeError):
            metadata = None
    else:
        metadata = None
    if metadata is None:
        if not check_robots(safe_url):
            raise PermissionError("robots.txt disallows this metadata request or could not be checked.")
        request = urllib.request.Request(safe_url, headers={"User-Agent": USER_AGENT, "Accept": "text/html"})
        with urllib.request.urlopen(request, timeout=TIMEOUT) as response:
            content_type = response.headers.get("Content-Type", "")
            if "text/html" not in content_type.lower():
                raise ValueError("Only public HTML pages are supported; binary/media downloads are disabled.")
            body = response.read(MAX_BYTES + 1)
        if len(body) > MAX_BYTES:
            raise ValueError("Page exceeds the metadata extraction size limit.")
        metadata = parse_html_metadata(body.decode("utf-8", errors="replace"), safe_url)
    return {
        "candidate_schema_version": "1.0.0",
        "candidate_only": True,
        "review_status": "needs_human_review",
        "platform": platform,
        "discipline_scope": [discipline] if discipline != "unspecified" else [],
        "title": metadata.get("title", ""),
        "creator": metadata.get("creator", ""),
        "canonical_url": metadata.get("canonical_url", safe_url),
        "description": metadata.get("description", ""),
        "language": "unknown",
        "resource_type": "video" if platform == "youtube" else "article",
        "rights": {"reuse": "link_only", "embedding": "not_checked"},
        "extraction_method": "youtube_oembed" if platform == "youtube" and metadata.get("thumbnail_url") else "public_html_metadata",
        "extracted_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "limitations": "Metadata only. No transcript, image, video, pin content or full article was copied. Verify author, language, steps, safety, link status and rights manually before curation.",
    }

def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url")
    parser.add_argument("--discipline", default="unspecified")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    candidate = extract_candidate(args.url, args.discipline)
    rendered = json.dumps(candidate, ensure_ascii=False, indent=2) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8")
        print(f"Saved review candidate: {args.output}")
    else:
        print(rendered)

if __name__ == "__main__":
    main()
