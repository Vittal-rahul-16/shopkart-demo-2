"""HTTP helper with retries."""
import time
import urllib.error
import urllib.request

RETRIES = 3


def request_with_retry(request, timeout=5):
    last_error = None
    for attempt in range(RETRIES):
        try:
            return urllib.request.urlopen(request, timeout=timeout)
        except (urllib.error.URLError, TimeoutError) as error:
            last_error = error
            time.sleep(1)
    raise last_error
