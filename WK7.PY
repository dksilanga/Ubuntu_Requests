import requests
import os
from urllib.parse import urlparse
import uuid

def fetch_images(urls):
    # Create directory for saving images
    os.makedirs("Fetched_Images", exist_ok=True)

    for url in urls:
        url = url.strip()
        if not url:
            continue

        try:
            # Make request with stream to check headers
            response = requests.get(url, stream=True, timeout=10)
            response.raise_for_status()

            # --- Precautions ---
            content_type = response.headers.get("Content-Type", "")
            if "image" not in content_type.lower():
                print(f"✗ Skipped (not an image): {url}")
                continue

            # Limit file size (e.g., 10MB max)
            content_length = response.headers.get("Content-Length")
            if content_length and int(content_length) > 10 * 1024 * 1024:
                print(f"✗ Skipped (file too large): {url}")
                continue

            # Extract filename or generate one
            parsed_url = urlparse(url)
            filename = os.path.basename(parsed_url.path)
            if not filename or '.' not in filename:
                filename = f"image_{uuid.uuid4().hex}.jpg"

            filepath = os.path.join("Fetched_Images", filename)

            # Prevent duplicates
            if os.path.exists(filepath):
                print(f"⚠️ Skipped duplicate: {filename}")
                continue

            # Save file in chunks
            with open(filepath, "wb") as f:
                for chunk in response.iter_content(chunk_size=8192):
                    f.write(chunk)

            print(f"✓ Successfully fetched: {filename}")
            print(f"✓ Image saved to {filepath}\n")

        except requests.exceptions.RequestException as e:
            print(f"✗ Connection error for {url}: {e}")
        except Exception as e:
            print(f"✗ Unexpected error for {url}: {e}")


def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    # Get multiple URLs from user
    user_input = input("Please enter image URLs (comma-separated):\n")
    urls = user_input.split(",")

    fetch_images(urls)

    print("Connection strengthened. Community enriched.")


if __name__ == "__main__":
    main()
