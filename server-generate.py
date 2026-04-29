import os
import json
import hashlib
import zipfile
import tomllib
import argparse

def get_file_hash(file_path):
    """Calculate the SHA256 hash of a file."""
    sha256_hash = hashlib.sha256()
    with open(file_path, "rb") as f:
        for byte_block in iter(lambda: f.read(4096), b""):
            sha256_hash.update(byte_block)
    return f"sha256:{sha256_hash.hexdigest()}"

def build_extension_index(directory, output_file):
    """Processes Blender extensions and generates a manifest index."""
    extension_data = []

    if not os.path.exists(directory):
        print(f"Error: Directory '{directory}' does not exist.")
        return

    # Normalize path and get the folder name for the relative URL
    target_dir = os.path.normpath(directory)
    folder_name = os.path.basename(target_dir)

    zip_files = [f for f in os.listdir(target_dir) if f.endswith('.zip')]
    print(f"Found {len(zip_files)} packages.")

    for zip_name in zip_files:
        zip_path = os.path.join(target_dir, zip_name)
        file_size = os.path.getsize(zip_path)
        file_hash = get_file_hash(zip_path)

        try:
            with zipfile.ZipFile(zip_path, 'r') as z:
                with z.open('blender_manifest.toml') as f:
                    manifest = tomllib.loads(f.read().decode('utf-8'))

                    entry = {
                        "schema_version": manifest.get("schema_version"),
                        "id": manifest.get("id"),
                        "name": manifest.get("name"),
                        "tagline": manifest.get("tagline"),
                        "version": manifest.get("version"),
                        "type": manifest.get("type"),
                        "maintainer": manifest.get("maintainer"),
                        "license": manifest.get("license"),
                        "blender_version_min": manifest.get("blender_version_min"),
                        **(
                            {"permissions": manifest["permissions"]}
                            if "permissions" in manifest
                            else {}
                        ),
                        "tags": manifest.get("tags", []),
                        "archive_url": f"./{folder_name}/{zip_name}",
                        "archive_size": file_size,
                        "archive_hash": file_hash,
                    }

                    extension_data.append(entry)

        except Exception as e:
            print(f"Error processing {zip_name}: {e}")

    final_output = {
        "version": "v1",
        "blocklist": [],
        "data": extension_data
    }

    with open(output_file, 'w') as f:
        json.dump(final_output, f, indent=2)

    print(f"Success: {output_file} created.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Generate a listing of all packages stored in a directory."
    )

    parser.add_argument(
        "--repo-dir",
        type=str,
        default="./",
        help="The remote repository directory."
    )

    args = parser.parse_args()
    build_extension_index(directory=args.repo_dir, output_file="index.json")
