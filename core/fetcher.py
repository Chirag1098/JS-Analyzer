import requests


class FetcherError(Exception):
    """Custom exception for fetcher-related errors."""
    pass


def fetch_page(url, headers=None, timeout=10):
    """
    Fetches raw HTML content of a web page.

    Args:
        url (str): Target URL
        headers (dict, optional): HTTP headers
        timeout (int): Request timeout in seconds

    Returns:
        str: HTML content of the page

    Raises:
        FetcherError: If request fails or response is invalid
    """

    try:
        response = requests.get(
            url,
            headers=headers,
            timeout=timeout
        )

        response.raise_for_status()

        if "text/html" not in response.headers.get("Content-Type", ""):
            raise FetcherError("Response is not HTML content")

        return response.text

    except requests.exceptions.Timeout:
        raise FetcherError("Request timed out")

    except requests.exceptions.ConnectionError:
        raise FetcherError("Connection error occurred")

    except requests.exceptions.HTTPError as e:
        raise FetcherError(f"HTTP error occurred: {e}")

    except requests.exceptions.RequestException as e:
        raise FetcherError(f"Request failed: {e}")
