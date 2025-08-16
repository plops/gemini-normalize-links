import html
from urllib.parse import urlparse, parse_qs

import requests
from bs4 import BeautifulSoup
from loguru import logger


def clean_google_redirect(redirect_url: str) -> str | None:
    """
    Extracts the clean, final URL from a Google redirect link.

    Args:
        redirect_url: The full Google redirect URL.

    Returns:
        The cleaned, un-redirected URL, or None if not found.
    """
    logger.debug(f"Cleaning Google redirect URL: {redirect_url}")
    parsed_url = urlparse(redirect_url)
    query_params = parse_qs(parsed_url.query)
    clean_url = query_params.get("q", [None])[0]
    if clean_url:
        logger.info(f"Extracted clean URL: {clean_url}")
    else:
        logger.warning(f"Could not extract clean URL from: {redirect_url}")
    return clean_url


def resolve_redirect(url: str) -> str:
    """
    Resolves a redirect URL to its final destination using a HEAD request.

    Args:
        url: The URL to resolve.

    Returns:
        The final URL after following redirects, or the original URL on error.
    """
    try:
        logger.info(f"Resolving redirect for: {url}")
        response = requests.head(url, allow_redirects=True, timeout=10)
        if response.url != url:
            logger.info(
                f"Redirect resolved: {url} -> {response.url} (status: {response.status_code})"
            )
        else:
            logger.info(
                f"URL is not a redirect: {url} (status: {response.status_code})"
            )
        return response.url
    except requests.RequestException as e:
        logger.error(f"Failed to resolve redirect for {url}: {e}")
        return url


def convert_to_markdown_list(html_snippet: str, youtube_format: bool = False) -> str:
    """
    Converts an HTML list of Google redirect links into a Markdown list
    with clean, direct links.

    Args:
        html_snippet: A string containing the HTML to convert.
        youtube_format: If True, formats output for YouTube descriptions.

    Returns:
        A string containing the formatted Markdown list.
    """
    soup = BeautifulSoup(html_snippet, "lxml")
    markdown_lines = []
    links = soup.find_all("a")
    logger.info(f"Found {len(links)} link(s) to process.")
    for i, link in enumerate(links):
        if link.has_attr("href"):
            redirect_url = link["href"]
            link_text = link.string or ""
            parsed_url = urlparse(redirect_url)

            clean_url = redirect_url
            if "google.com" in parsed_url.netloc and "q" in parse_qs(parsed_url.query):
                clean_url = clean_google_redirect(redirect_url) or redirect_url
                # Also resolve if the cleaned URL is a vertexai redirect
                parsed_clean_url = urlparse(clean_url)
                if "vertexaisearch.cloud.google.com" in parsed_clean_url.netloc:
                    clean_url = resolve_redirect(clean_url)
            elif "vertexaisearch.cloud.google.com" in parsed_url.netloc:
                clean_url = resolve_redirect(redirect_url)
            else:
                logger.debug(f"URL does not appear to be a redirect: {redirect_url}")

            if clean_url:
                if youtube_format:
                    # Format for YouTube: [1] example_com/path
                    parsed_clean_url = urlparse(clean_url)
                    yt_netloc = parsed_clean_url.netloc.replace(".", "_")
                    yt_url = f"{yt_netloc}{parsed_clean_url.path}"
                    if parsed_clean_url.query:
                        yt_url += f"?{parsed_clean_url.query}"
                    markdown_lines.append(f"* [{i+1}] {yt_url}")
                else:
                    # Standard Markdown format
                    markdown_lines.append(
                        f"* [{html.unescape(link_text.strip())}]({clean_url})"
                    )
    return "\n".join(markdown_lines)
