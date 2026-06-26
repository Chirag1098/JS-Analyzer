"""Download and store JavaScript files."""

import os
from urllib.parse import urlparse
import requests


class DownloaderError(Exception):
    """
    Custom exception for downloader-related failures.
    """
    pass


def download_js_files(js_urls, output_directory):
    """
    Downloads JavaScript files and stores them locally.

    Args:
        js_urls (list[str]): JavaScript URLs
        output_directory (str): Destination folder

    Returns:
        list[str]: Paths of successfully downloaded files

    Raises:
        DownloaderError
    """

    downloaded_files = []

    try:
        os.makedirs(output_directory, exist_ok=True)

        for url in js_urls:
            try:
                response = requests.get(url, timeout=10)
                response.raise_for_status()

                parsed_url = urlparse(url)

                filename = os.path.basename(parsed_url.path)

                if not filename:
                    filename = "unnamed.js"

                file_path = os.path.join(output_directory, filename)

                # Skip if file already exists
                if os.path.exists(file_path):
                    continue

                with open(file_path, "wb") as file:
                    file.write(response.content)

                downloaded_files.append(file_path)

            except requests.exceptions.RequestException as e:
                print(f"[!] Failed to download {url}: {e}")

            except OSError as e:
                print(f"[!] Failed to save file from {url}: {e}")

        return downloaded_files

    except Exception as e:
        raise DownloaderError(
            f"Downloader module failed: {e}"
        )