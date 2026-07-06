"""Polite HTTP fetching: rate limiting, retries, robots.txt awareness.

Marketplaces aggressively block automated traffic. This fetcher keeps request
volume low and identifiable failures loud, so you know when you're being
served a CAPTCHA instead of silently analyzing garbage.
"""
from __future__ import annotations

import random
import time
import urllib.robotparser
from urllib.parse import urlparse

import requests

USER_AGENTS = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36",
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36",
]

BLOCK_MARKERS = [
    "captcha",
    "robot check",
    "automated access",
    "unusual traffic",
    "access denied",
]


class BlockedError(RuntimeError):
    """Raised when the site is serving a bot wall instead of content."""


class Fetcher:
    def __init__(self, delay: float = 3.0, timeout: float = 20.0,
                 respect_robots: bool = True, render: bool = False):
        self.delay = delay
        self.timeout = timeout
        self.respect_robots = respect_robots
        self.render = render
        self._last_request = 0.0
        self._robots_cache: dict[str, urllib.robotparser.RobotFileParser] = {}
        self.session = requests.Session()
        self.session.headers.update({
            "User-Agent": random.choice(USER_AGENTS),
            "Accept-Language": "en-US,en;q=0.9",
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        })

    def _robots_allows(self, url: str) -> bool:
        parsed = urlparse(url)
        base = f"{parsed.scheme}://{parsed.netloc}"
        rp = self._robots_cache.get(base)
        if rp is None:
            # Fetch robots.txt with our own session (robotparser's built-in
            # fetch uses urllib, which breaks behind proxies) and fail open
            # when robots.txt is missing or unreachable.
            rp = urllib.robotparser.RobotFileParser()
            try:
                resp = self.session.get(f"{base}/robots.txt", timeout=self.timeout)
                if resp.status_code == 200:
                    rp.parse(resp.text.splitlines())
                else:
                    rp.allow_all = True
            except requests.RequestException:
                rp.allow_all = True
            self._robots_cache[base] = rp
        try:
            return rp.can_fetch(self.session.headers["User-Agent"], url)
        except Exception:
            return True

    def _throttle(self):
        elapsed = time.time() - self._last_request
        wait = self.delay + random.uniform(0, 1.5) - elapsed
        if wait > 0:
            time.sleep(wait)
        self._last_request = time.time()

    def get(self, url: str, retries: int = 3) -> str:
        """Fetch a URL and return HTML text. Raises BlockedError on bot walls."""
        if self.respect_robots and not self._robots_allows(url):
            raise BlockedError(
                f"robots.txt disallows fetching {url}. "
                "Use the site's official API or an approved data provider instead."
            )
        if self.render:
            return self._get_rendered(url)

        last_exc: Exception | None = None
        for attempt in range(retries):
            self._throttle()
            try:
                resp = self.session.get(url, timeout=self.timeout)
                if resp.status_code in (403, 429, 503):
                    raise BlockedError(
                        f"HTTP {resp.status_code} from {urlparse(url).netloc} — "
                        "the site is rate-limiting or blocking automated requests."
                    )
                resp.raise_for_status()
                lowered = resp.text[:4000].lower()
                if any(marker in lowered for marker in BLOCK_MARKERS):
                    raise BlockedError(
                        f"{urlparse(url).netloc} served a bot-check page instead of content."
                    )
                return resp.text
            except BlockedError:
                raise
            except requests.RequestException as exc:
                last_exc = exc
                time.sleep(2 ** attempt)
        raise RuntimeError(f"Failed to fetch {url} after {retries} attempts: {last_exc}")

    def _get_rendered(self, url: str) -> str:
        """Render the page with a real browser (for JS-heavy sites)."""
        try:
            from playwright.sync_api import sync_playwright
        except ImportError as exc:
            raise RuntimeError(
                "--render requires playwright: pip install playwright"
            ) from exc
        self._throttle()
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            page = browser.new_page(user_agent=self.session.headers["User-Agent"])
            page.goto(url, wait_until="domcontentloaded", timeout=int(self.timeout * 1000))
            page.wait_for_timeout(2500)
            html = page.content()
            browser.close()
        lowered = html[:4000].lower()
        if any(marker in lowered for marker in BLOCK_MARKERS):
            raise BlockedError(f"{urlparse(url).netloc} served a bot-check page (rendered).")
        return html
