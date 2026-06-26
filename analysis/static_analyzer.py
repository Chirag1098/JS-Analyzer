"""Very small static analyzer for JS content."""
"""
MARK-I : Static Analyzer Module
-------------------------------

Performs passive static analysis of downloaded JavaScript files.

Current Scope:
- Endpoint extraction
- URL extraction
- Storage usage detection
- Authentication keyword detection
- Administrative keyword detection

"""

import os
import re


class StaticAnalyzerError(Exception):
    """
    Custom exception for static analyzer failures.
    """
    pass


def analyze_file(file_path):
    """
    Analyze a JavaScript file and extract useful findings.

    Args:
        file_path (str): Path to JavaScript file

    Returns:
        dict: Structured findings
    """

    try:
        with open(file_path, "r", encoding="utf-8", errors="ignore") as file:
            content = file.read()

        findings = {
            "file": os.path.basename(file_path),
            "endpoints": [],
            "urls": [],
            "storage_usage": [],
            "auth_keywords": [],
            "admin_keywords": []
        }

        # ----------------------------------------
        # Endpoint Discovery
        # ----------------------------------------
        endpoint_pattern = re.compile(
            r'["\'](\/api\/[^"\']+)["\']',
            re.IGNORECASE
        )

        findings["endpoints"] = list(
            set(endpoint_pattern.findall(content))
        )

        # ----------------------------------------
        # URL Discovery
        # ----------------------------------------
        url_pattern = re.compile(
            r'https?:\/\/[^\s"\']+',
            re.IGNORECASE
        )

        findings["urls"] = list(
            set(url_pattern.findall(content))
        )

        # ----------------------------------------
        # Storage Usage Detection
        # ----------------------------------------
        storage_keywords = [
            "localStorage",
            "sessionStorage",
            "indexedDB"
        ]

        for keyword in storage_keywords:
            if keyword in content:
                findings["storage_usage"].append(keyword)

        # ----------------------------------------
        # Authentication Keywords
        # ----------------------------------------
        auth_keywords = [
            "login",
            "logout",
            "auth",
            "jwt",
            "token",
            "oauth"
        ]

        for keyword in auth_keywords:
            if re.search(rf"\b{keyword}\b", content, re.IGNORECASE):
                findings["auth_keywords"].append(keyword)

        # ----------------------------------------
        # Administrative Keywords
        # ----------------------------------------
        admin_keywords = [
            "admin",
            "dashboard",
            "role",
            "privilege",
            "management"
        ]

        for keyword in admin_keywords:
            if re.search(rf"\b{keyword}\b", content, re.IGNORECASE):
                findings["admin_keywords"].append(keyword)

        return findings

    except FileNotFoundError:
        raise StaticAnalyzerError(
            f"JavaScript file not found: {file_path}"
        )

    except PermissionError:
        raise StaticAnalyzerError(
            f"Permission denied while reading: {file_path}"
        )

    except Exception as e:
        raise StaticAnalyzerError(
            f"Static analysis failed: {e}"
        )
