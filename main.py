from core.fetcher import fetch_page
from core.js_discovery import discover_js_files
from core.downloader import download_js_files

from analysis.static_analyzer import analyze_file
from analysis.importance import prioritize_findings

from reporting.reporter import generate_report


def main():

    try:

        print("=" * 60)
        print("MARK-I SYSTEM ONLINE")
        print("=" * 60)

        print("\n[TARGETING] Acquiring target URL...")

        target_url = input(
            "Enter target URL: "
        ).strip()

        print("\n[RECON] Retrieving target page...")

        html_content = fetch_page(
            target_url
        )

        print(
            "\n[SCANNER] "
            "Searching for JavaScript assets..."
        )

        js_urls = discover_js_files(
            html_content,
            target_url
        )

        print(
            f"[SCANNER] "
            f"{len(js_urls)} JavaScript asset(s) detected."
        )

        print(
            "\n[ACQUISITION] "
            "Downloading JavaScript assets..."
        )

        downloaded_files = download_js_files(
            js_urls,
            "data/js_files"
        )

        print(
            f"[ACQUISITION] "
            f"{len(downloaded_files)} asset(s) secured."
        )

        print(
            "\n[ANALYZER] "
            "Inspecting downloaded assets..."
        )

        findings = []

        for file_path in downloaded_files:

            analysis_result = analyze_file(
                file_path
            )

            prioritized_result = (
                prioritize_findings(
                    analysis_result
                )
            )

            findings.append(
                prioritized_result
            )

        print(
            "\n[THREAT-ASSESSMENT] "
            "Prioritizing findings..."
        )

        print(
            "\n[REPORTING] "
            "Compiling mission report..."
        )

        report_path = generate_report(
            target_url=target_url,
            total_js_files=len(js_urls),
            findings=findings,
            output_path=(
                "reporting/reports/"
                "MARK-I_Report.docx"
            )
        )

        print(
            f"[REPORTING] "
            f"Report generated: {report_path}"
        )

        print("\n" + "=" * 60)
        print("MARK-I MISSION COMPLETE")
        print("=" * 60)

    except Exception as e:

        print(
            f"\n[SYSTEM FAILURE] {e}"
        )

        print(
            "[SYSTEM] Emergency shutdown initiated."
        )


if __name__ == "__main__":
    main()