"""HTTP helper with retries and exponential backoff."""
import time
import urllib.error
import urllib.request

RETRIES = 3
BASE_DELAY = 1


def request_with_retry(request, timeout=5):
    last_error = None
    for attempt in range(RETRIES):
        try:
            return urllib.request.urlopen(request, timeout=timeout)
        except (urllib.error.URLError, TimeoutError) as error:
            last_error = error
            time.sleep(BASE_DELAY * 2 ** attempt)
    raise last_error
