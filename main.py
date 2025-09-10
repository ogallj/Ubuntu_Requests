import os
import requests
from urllib.parse import urlparse

def download_image():
    # Prompt user for image URL
    url = input("Enter the image URL: ").strip()

    try:
        # Send HTTP GET request
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Check for HTTP errors

        # Extract filename from URL or generate one
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)
        if not filename:
            filename = "downloaded_image.jpg"

        # Create directory if it doesn't exist
        save_dir = "Fetched_Images"
        os.makedirs(save_dir, exist_ok=True)

        # Full path to save the image
        file_path = os.path.join(save_dir, filename)

        # Save image in binary mode
        with open(file_path, "wb") as f:
            f.write(response.content)

        print(f"Image saved successfully at '{file_path}'.")

    except requests.exceptions.RequestException as e:
        print(f"Error fetching the image: {e}")

if __name__ == "__main__":
    download_image()
