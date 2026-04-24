#!/usr/bin/env python3
import os
import shutil
import pandas as pd
from pathlib import Path

def find_and_copy_roms(excel_file, source_dir, dest_dir):
    """
    Read Excel file, find selected ROMs in source directory, and copy to destination.

    Args:
        excel_file: Path to Excel file with game list
        source_dir: Directory to search for ROM files
        dest_dir: Directory to copy selected ROMs to
    """
    # Read the Excel file
    print(f"Reading {excel_file}...")
    df = pd.read_excel(excel_file)

    # Filter for selected games (any non-empty value in Selected column)
    selected = df[df['Selected'].notna() & (df['Selected'] != '')]

    if len(selected) == 0:
        print("\nNo games marked as selected in the Excel file.")
        print("Please edit the Excel file and put any value (like 'x' or 'yes') in the 'Selected' column for games you want.")
        return

    print(f"\nFound {len(selected)} selected games")

    # Create destination directory if it doesn't exist
    os.makedirs(dest_dir, exist_ok=True)

    # ROM file extensions to search for
    extensions = ['.zip', '.7z', '.rar']

    # Track results
    found = []
    not_found = []
    copied = []

    print(f"\nSearching in: {source_dir}")
    print(f"Copying to: {dest_dir}\n")

    for idx, row in selected.iterrows():
        filename = row['Filename']
        game_name = row['Game Name']

        # Look for the ROM file with various extensions
        found_file = None
        for ext in extensions:
            rom_path = Path(source_dir) / f"{filename}{ext}"
            if rom_path.exists():
                found_file = rom_path
                break

        if found_file:
            # Copy the file
            dest_path = Path(dest_dir) / found_file.name
            try:
                shutil.copy2(found_file, dest_path)
                print(f"✓ Copied: {filename}{found_file.suffix} - {game_name}")
                found.append(filename)
                copied.append(str(found_file))
            except Exception as e:
                print(f"✗ Error copying {filename}: {e}")
                not_found.append(filename)
        else:
            print(f"✗ Not found: {filename} - {game_name}")
            not_found.append(filename)

    # Summary
    print(f"\n{'='*60}")
    print(f"Summary:")
    print(f"  Selected: {len(selected)} games")
    print(f"  Found & Copied: {len(copied)} games")
    print(f"  Not Found: {len(not_found)} games")
    print(f"{'='*60}")

    if not_found:
        print(f"\nMissing ROMs saved to: missing_roms.txt")
        with open('missing_roms.txt', 'w') as f:
            f.write("Missing ROM files:\n")
            f.write("=" * 60 + "\n")
            for rom in not_found:
                game_info = df[df['Filename'] == rom].iloc[0]
                f.write(f"{rom} - {game_info['Game Name']}\n")

if __name__ == '__main__':
    import sys

    if len(sys.argv) < 3:
        print("Usage: python copy_selected_roms.py <source_directory> <destination_directory> [excel_file]")
        print("\nExample:")
        print("  python copy_selected_roms.py /path/to/roms /path/to/output fbneo_arcade_games.xlsx")
        print("\nThis will:")
        print("  1. Read the Excel file and find games marked in the 'Selected' column")
        print("  2. Search the source directory for those ROM files (.zip, .7z, .rar)")
        print("  3. Copy found ROMs to the destination directory")
        sys.exit(1)

    source = sys.argv[1]
    destination = sys.argv[2]
    excel = sys.argv[3] if len(sys.argv) > 3 else 'fbneo_arcade_games.xlsx'

    if not os.path.exists(source):
        print(f"Error: Source directory '{source}' does not exist")
        sys.exit(1)

    if not os.path.exists(excel):
        print(f"Error: Excel file '{excel}' does not exist")
        sys.exit(1)

    find_and_copy_roms(excel, source, destination)
