import requests
import os
from urllib.parse import urlparse
import hashlib

def get_filename_from_url(url, content=None):
    """Extract a filename from the URL or generate one based on content hash."""
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)

    if not filename:  # If no filename in URL
        if content:  # Generate a unique name from content hash
            filehash = hashlib.md5(content).hexdigest()[:10]
            filename = f"image_{filehash}.jpg"
        else:
            filename = "downloaded_image.jpg"

    return filename


def fetch_image(url):
    """Fetch and save an image from a given URL."""
    try:
        # Fetch image
        response = requests.get(url, timeout=10, stream=True)
        response.raise_for_status()

        # Basic security check: Content-Type should be an image
        content_type = response.headers.get("Content-Type", "")
        if not content_type.startswith("image/"):
            print(f"✗ Skipping {url} (Not an image, got {content_type})")
            return

        # Create directory if it doesn't exist
        os.makedirs("Fetched_Images", exist_ok=True)

        # Determine filename
        content = response.content
        filename = get_filename_from_url(url, content)
        filepath = os.path.join("Fetched_Images", filename)

        # Prevent duplicates
        if os.path.exists(filepath):
            print(f"⚠ Skipping duplicate: {filename}")
            return

        # Save image
        with open(filepath, "wb") as f:
            f.write(content)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error for {url}: {e}")
    except Exception as e:
        print(f"✗ An error occurred with {url}: {e}")


def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    # Accept multiple URLs (comma separated)
    urls = input("Please enter image URLs (comma separated): ").split(",")

    for url in urls:
        fetch_image(url.strip())

    print("\nConnection strengthened. Community enriched.")


if __name__ == "__main__":
    main()
