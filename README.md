# Normalize Links

When using Google AI Studio with Google Search grounding enabled, the generated source links are long URLs that point to a Google server (like `google.com` or `vertexaisearch.cloud.google.com`) which then redirect to the final destination.

This script cleans these links by resolving the redirects. The intended workflow is to use the browser's "Inspect" tool to copy the HTML of the links, save it to a file (e.g., `input.html`), and then run this script to produce a clean list of final URLs in Markdown format.

## Setup

This project uses `uv` for package management.

1.  **Install `uv`**:
    If you don't have `uv` installed, use one of the following methods.

    **macOS and Linux**:
    ```shell
    curl -LsSf https://astral.sh/uv/install.sh | sh
    ```

    **Windows (PowerShell)**:
    ```shell
    irm https://astral.sh/uv/install.ps1 | iwr
    ```
    For other installation methods, like Homebrew or Pipx, refer to the [official `uv` documentation](https://docs.astral.sh/uv/install/). [4]

2.  **Create Virtual Environment and Install Dependencies**:
    Run the following command in the root of the project directory:
    ```shell
    uv sync --all-extras
    ```
    This command creates a virtual environment in a `.venv` directory and installs the exact dependencies specified in `uv.lock`. [15]

## Usage

The script can read from a file or from standard input. You can run the script using `uv run`, which executes commands within the project's virtual environment. [2, 3]

### From a file

1.  Save your HTML snippet to a file (e.g., `input.html`).
2.  Run the script:
    ```shell
    uv run normalize-links input.html
    ```

### From standard input (piping)

You can pipe the HTML content directly to the script:

```shell
cat input.html | uv run normalize-links
```

### Example

1.  Copy the HTML link elements from your browser's developer tools and save them to a file named `input.html`.

    **`input.html`**
    ```html
    <a href="https://www.google.com/url?q=https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFURCucf7QCDWqJC-TeCYjO2I2pD_T9q3C8D6I6_DU5rhtECZx6pz6hmWdk3w-m7abbuAQc-FDuRGTs8CF3itRbtVZqHOHZINj72o3I0nyxBjYw_BSSuCfDXYjGeMKGKOUkzs6KdKyKiM4V42XEWQqgHXFKV8yu6zLnPYc5WSt16DBmonBqaoZoJUn0Z_zmk3d8_nn-vAgrNoYpk3w0xIILz3gMQQ%3D%3D&amp;sa=D&amp;ust=1723361314125000&amp;usg=AOvVaw0Q...">[1]</a>
    <a href="https://www.google.com/url?q=https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEbUQQF6qggmoSgqDTT-ljrWmq5YPOX-IErKh831GQJoon7CwdJBkqe5MEWTzJ0qbNAmxgjwxUqPdEcXKLrHkwru6PQp9TEo5aBDMcTzelSDmr8OXaajTFw2mUi29_gUcBERhttkyH-EM6pCemcV0sUDq64HGPHbWcwK6PSrsfrBaJgvvULt3-UmOxfMH9YRAdy4PHE3fUjWkLCH_oDs-NxmjHnn0GjSYM3rHoZ8Mr8M66DKNkz5HkHrN8hoDfWqKzGqg%3D%3D&amp;sa=D&amp;ust=1723361314569000&amp;usg=AOvVaw2I...">[2]</a>
    <a href="https://www.google.com/url?q=https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHDFvbBHJk1uiCU2NqzX_QgHPjoKCzorhihznTZ2_rgw6QyjZA4HL5ip4HjKEiSArknoMdFrP-zurl_Ffm_wLxeWY2k7-5biKC7189hY-77K-x-0F7OlEU0vCXnT_YlziWrG84d-vSbd0uuWSSwNTWvVWjmQrDhUZHfrvoUfeyDRxHgr_tkhuKazmVctA4WShnyKiRnEp3R0N9SQOyzQgEoGSISUvcSx9Yi_zRX&amp;sa=D&amp;ust=1723361315458000&amp;usg=AOvVaw1b...">[3]</a>
    ```

2.  Run the script with the `--youtube` flag to format the output for a YouTube description.

    ```shell
    uv run normalize-links --youtube input.html
    ```

3.  The script will process the file and print the cleaned, final links to standard output.

    **Output:**
    ```text
    * [1] www_democracydocket_com/opinion/the-trump-administration-is-turning-local-police-into-ice-agents/
    * [2] www_realinstitutoelcano_org/en/analyses/assessing-trumps-aggressive-deportation-goals-part-1-how-many-migrants-and-which-ones/
    * [3] www_latimes_com/california/story/2025-08-08/how-many-citizens-have-been-arrested-in-immigration-crackdown
    ```

### YouTube Format

To get output suitable for a YouTube video description, use the `--youtube` flag. This will format links with reference numbers and make them plain text (e.g., `www_example_com/page`).

```shell
uv run normalize-links --youtube input.html
```

Or with a pipe:

```shell
cat input.html | uv run normalize-links --youtube
```
