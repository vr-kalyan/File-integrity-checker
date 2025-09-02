import os
import hashlib
import json
from datetime import datetime

def calculate_sha256(file_path):
    
    """Calculate SHA256 hash of the file."""
    sha256_hash = hashlib.sha256()
    try:
        with open(file_path, "rb") as f:
            for byte_block in iter(lambda: f.read(4096), b""):
                sha256_hash.update(byte_block)
    except Exception as e:
        print(f"Error reading {file_path}: {e}")
        return None
    return sha256_hash.hexdigest()

def create_manifest(directory, manifest_path):
    
    """Scan files, calculate their hashes, and save to manifest."""
    manifest = {}
    for root, _, files in os.walk(directory):
        for name in files:
            file_path = os.path.join(root, name)
            rel_path = os.path.relpath(file_path, directory)
            file_hash = calculate_sha256(file_path)
            if file_hash:
                manifest[rel_path] = file_hash
    with open(manifest_path, 'w') as f:
        json.dump(manifest, f, indent=4)
    print(f"Manifest created at {manifest_path}")

def check_integrity(directory, manifest_path):
    
    """Compare current hashes to manifest and report changes."""
    with open(manifest_path, 'r') as f:
        old_manifest = json.load(f)

    current_manifest = {}
    for root, _, files in os.walk(directory):
        for name in files:
            file_path = os.path.join(root, name)
            rel_path = os.path.relpath(file_path, directory)
            file_hash = calculate_sha256(file_path)
            if file_hash:
                current_manifest[rel_path] = file_hash

    added = [f for f in current_manifest if f not in old_manifest]
    deleted = [f for f in old_manifest if f not in current_manifest]
    modified = [f for f in current_manifest if f in old_manifest and current_manifest[f] != old_manifest[f]]

       
    # finding added, deleted, modified lists
    
    print("\nFile Integrity Changes:")
    if added:
        print("Added Files:", added)
        for f in added:
            log_change('ADDED', directory, f)
    if deleted:
        print("Deleted Files:", deleted)
        for f in deleted:
            log_change('DELETED', directory, f)
    if modified:
        print("Modified Files:", modified)
        for f in modified:
            log_change('MODIFIED', directory, f)

    if not (added or deleted or modified):
        print("No changes detected. All files are intact.")



def log_change(change_type, directory, file_path):
    
    """Log file changes with timestamp, size, and last modified time"""
    
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    full_path = os.path.join(directory, file_path)
    file_size = "N/A"
    mod_time = "N/A"

    if os.path.exists(full_path):
        file_size = os.path.getsize(full_path)
        mod_time = datetime.fromtimestamp(os.path.getmtime(full_path)).strftime("%Y-%m-%d %H:%M:%S")

    log_message = (f"{timestamp} - {change_type}: {file_path} | Size: {file_size} bytes | "
                   f"Last Modified: {mod_time}\n")

    with open("change_log.txt", "a") as log_file:
        log_file.write(log_message)
    


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description='File Integrity Checker')
    parser.add_argument("mode", choices=["create", "check"], help="Mode: create manifest or check integrity.")
    parser.add_argument("directory", help="Directory to monitor")
    parser.add_argument("manifest", help="Path to manifest file")

    args = parser.parse_args()

    if args.mode == "create":
        create_manifest(args.directory, args.manifest)
    elif args.mode == "check":
        check_integrity(args.directory, args.manifest)