"""
MARK-I : JavaScript Discovery Module
-----------------------------------

Purpose:
--------
This module is responsible for discovering and enumerating JavaScript files
associated with a web application page. It performs passive reconnaissance
by analyzing HTML content and extracting references to external JavaScript assets.

Scope (Current Phase):
----------------------
- Identify <script> tags with a 'src' attribute
- Extract JavaScript file URLs
- Normalize relative and absolute URLs
- Remove duplicate JavaScript references
- Return a clean list of JavaScript asset URLs

Out of Scope (Intentional):
---------------------------
- Downloading JavaScript files
- Executing JavaScript code
- Analyzing JavaScript content
- Detecting vulnerabilities
- Active interaction with the target application

Inputs:
-------
- Raw HTML content (provided by fetcher module)
- Base URL of the target web application

Outputs:
--------
- A list of unique, fully qualified JavaScript file URLs

Design Considerations:
----------------------
- Passive and non-intrusive operation
- No network requests should be made in this module
- No printing or logging (handled by reporting layer)
- This module should be reusable and testable in isolation

Limitations (Current Version):
------------------------------
- Does not detect dynamically loaded JavaScript
- Does not inspect inline <script> blocks
- Does not extract JavaScript URLs from AJAX or fetch calls


Ethical Note:
-------------
This module is intended strictly for authorized security testing
and academic research. It performs passive asset discovery only.

"""


from bs4 import BeautifulSoup
from urllib.parse import urljoin
import re

def discover_js_files(html_content, base_url):
    """
    Discover JavaScript file references from HTML.

    Args:
        html_content (str): Raw HTML content
        base_url (str): Base URL of the website

    Returns:
        list[str]: Unique JavaScript file URLs
    """
    soup = BeautifulSoup(html_content, 'html.parser')
    js_urls = set()

    # Extract from <script src="...">
    for script in soup.find_all('script', src=True):
        full_url = urljoin(base_url, script.get('src'))
        js_urls.add(full_url)


    inline_scripts = soup.find_all("script", src=False)
    js_pattern = re.compile(
        r"""['"]([^'"]+\.js)['"]""",
        re.IGNORECASE
    )

    for script in inline_scripts:
        if script.string:
            for match in js_pattern.finditer(script.string):
                js_url = match.group(1)
                full_url = urljoin(base_url, js_url)
                js_urls.add(full_url)

    return list(js_urls)