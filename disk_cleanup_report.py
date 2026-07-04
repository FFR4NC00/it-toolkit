"""
disk_cleanup_report.py
----------------------
Scans a directory and generates a report of large files and files that haven't
been accessed in a long time. Helps identify candidates for cleanup to free up disk space.

No external dependencies required.
"""

import os
import datetime


# Configuration
SCAN_PATH = os.path.expanduser("~")   # Scans the user's home directory by default
SIZE_THRESHOLD_MB = 100               # Flag files larger than this (in MB)
DAYS_UNUSED = 365                     # Flag files not accessed in this many days
MAX_RESULTS = 20                      # Limit output to top N files per category


def scan_files(path):
    """Walks a directory tree and collects file metadata."""
    files = []
    for dirpath, _, filenames in os.walk(path):
        for filename in filenames:
            filepath = os.path.join(dirpath, filename)
            try:
                stat = os.stat(filepath)
                files.append({
                    "path": filepath,
                    "size_mb": stat.st_size / (1024 ** 2),
                    "last_accessed": datetime.datetime.fromtimestamp(stat.st_atime),
                })
            except (PermissionError, FileNotFoundError):
                # Skip files we can't read
                continue
    return files


def find_large_files(files):
    """Returns files over the size threshold, sorted largest first."""
    large = [f for f in files if f["size_mb"] >= SIZE_THRESHOLD_MB]
    return sorted(large, key=lambda f: f["size_mb"], reverse=True)[:MAX_RESULTS]


def find_old_files(files):
    """Returns files not accessed within the threshold, sorted oldest first."""
    cutoff = datetime.datetime.now() - datetime.timedelta(days=DAYS_UNUSED)
    old = [f for f in files if f["last_accessed"] < cutoff]
    return sorted(old, key=lambda f: f["last_accessed"])[:MAX_RESULTS]


def format_size(mb):
    """Formats a size in MB into a readable string."""
    if mb >= 1024:
        return f"{mb / 1024:.2f} GB"
    return f"{mb:.2f} MB"


def main():
    print(f"\nDisk Cleanup Report -- {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Scanning: {SCAN_PATH}\n")
    print("This may take a moment...\n")

    files = scan_files(SCAN_PATH)

    # Large files
    print(f"{'=' * 60}")
    print(f"  LARGE FILES (over {SIZE_THRESHOLD_MB} MB)")
    print(f"{'=' * 60}")
    large_files = find_large_files(files)
    if large_files:
        for f in large_files:
            print(f"  {format_size(f['size_mb']):<12} {f['path']}")
    else:
        print("  No large files found.")

    # Old files
    print(f"\n{'=' * 60}")
    print(f"  UNUSED FILES (not accessed in {DAYS_UNUSED}+ days)")
    print(f"{'=' * 60}")
    old_files = find_old_files(files)
    if old_files:
        for f in old_files:
            accessed = f["last_accessed"].strftime("%Y-%m-%d")
            print(f"  Last accessed {accessed}   {f['path']}")
    else:
        print("  No old unused files found.")

    print(f"\n{'=' * 60}")
    print(f"  Total files scanned: {len(files)}")
    print(f"{'=' * 60}\n")


if __name__ == "__main__":
    main()
