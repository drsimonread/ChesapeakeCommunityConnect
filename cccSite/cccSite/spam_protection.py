"""Slowing down password guessing and form spam (issue #116, SEC-17).

Rate limits count recent attempts in Django's cache (a sliding window), so the sixth wrong password in any
60 seconds is refused, not just the sixth in a calendar minute. The honeypot is a hidden form field that
people never see or fill in, but spam bots usually do (templates: {% include "honeypot_field.html" %}).

The cache is Django's default in-memory cache unless CACHES is set. On a server with several worker
processes each keeps its own counts, so set CACHES to a shared cache (database or Redis) there.
"""
import hashlib
import time

from django.conf import settings
from django.core.cache import cache

HONEYPOT_FIELD = "website"

SPAM_MESSAGE = "Your submission could not be accepted."
TOO_OFTEN_MESSAGE = "You're doing that too often. Please wait a few minutes and try again."

# how many attempts are allowed in how many seconds
SIGNIN_FAILURES_PER_USERNAME = (5, 60)
SIGNIN_FAILURES_PER_IP = (20, 60)
FORM_LIMITS = {
    "signup": (5, 60 * 60),
    "contact": (5, 10 * 60),
    "comment": (10, 60),
    "report": (10, 10 * 60),
}


def client_ip(request):
    """The visitor's IP address. Behind a proxy or load balancer (e.g. App Engine) REMOTE_ADDR is the proxy's,
    so set RATELIMIT_PROXY_COUNT to how many proxies add themselves to X-Forwarded-For."""
    proxies = getattr(settings, "RATELIMIT_PROXY_COUNT", 0)
    forwarded = [ip.strip() for ip in request.META.get("HTTP_X_FORWARDED_FOR", "").split(",") if ip.strip()]
    if proxies and len(forwarded) >= proxies:
        return forwarded[-proxies]
    return request.META.get("REMOTE_ADDR", "")


def _cache_key(scope, identity):
    digest = hashlib.sha256(str(identity).strip().lower().encode()).hexdigest()
    return f"ratelimit:{scope}:{digest}"


def _recent(scope, identity, period):
    now = time.time()
    return [t for t in cache.get(_cache_key(scope, identity), []) if now - t < period]


def too_many(scope, identity, limit, period):
    return len(_recent(scope, identity, period)) >= limit


def record(scope, identity, period):
    attempts = _recent(scope, identity, period) + [time.time()]
    cache.set(_cache_key(scope, identity), attempts, period)


def clear(scope, identity):
    cache.delete(_cache_key(scope, identity))


def is_spam(request):
    return bool(request.POST.get(HONEYPOT_FIELD, "").strip())


def check_form(request, kind):
    """For a form POST: returns an error message to show, or None if the submission may go ahead.
    Every submission counts towards the limit, whether or not it then succeeds."""
    if is_spam(request):
        return SPAM_MESSAGE
    limit, period = FORM_LIMITS[kind]
    identity = request.session.get("user") or client_ip(request)
    if too_many(kind, identity, limit, period):
        return TOO_OFTEN_MESSAGE
    record(kind, identity, period)
    return None
