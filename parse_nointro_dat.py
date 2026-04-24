#!/usr/bin/env python3
"""
Parse No-Intro DAT files and filter for US-only releases.
Creates both an Excel file and a filtered DAT file for ROM managers.
"""

import xml.etree.ElementTree as ET
import pandas as pd
import re
from pathlib import Path
import sys

def is_us_release(game_name):
    """
    Check if a game is a US release based on naming conventions.
    No-Intro uses standardized region tags.
    """
    # US region indicators
    us_patterns = [
        r'\(USA\)',
        r'\(US\)',
        r'\(USA, ',  # Games released in USA and other regions
        r'\(World\)',  # World releases are typically US-compatible
    ]

    # European/Japanese/Other regions to exclude when they're exclusive
    exclude_patterns = [
        r'\(Europe\)(?!.*USA)',  # Europe only (not if USA is also listed)
        r'\(Japan\)(?!.*USA)',   # Japan only
        r'\(Germany\)',
        r'\(France\)',
        r'\(Spain\)',
        r'\(Italy\)',
        r'\(Korea\)',
        r'\(Brazil\)',
        r'\(Australia\)',
        r'\(Asia\)',
        r'\(China\)',
    ]

    # Check for US indicators
    has_us = any(re.search(pattern, game_name, re.IGNORECASE) for pattern in us_patterns)

    # Check for exclusive non-US regions
    is_exclusive_other = any(re.search(pattern, game_name, re.IGNORECASE) for pattern in exclude_patterns)

    return has_us and not is_exclusive_other

def should_exclude(game_name):
    """
    Check if a game should be excluded (unlicensed, beta, prototype, etc.)
    """
    exclude_patterns = [
        r'\(Unl\)',           # Unlicensed
        r'\(Proto',           # Prototype
        r'\(Beta',            # Beta
        r'\(Sample',          # Sample
        r'\(Demo\)',          # Demo
        r'\(Pirate',          # Pirate
        r'\(Hack\)',          # Hack
        r'\(Aftermarket\)',   # Aftermarket homebrew
        r'\[BIOS\]',          # BIOS
        r'\[b\d',             # Bad dump
    ]

    return any(re.search(pattern, game_name, re.IGNORECASE) for pattern in exclude_patterns)

def parse_nointro_dat(dat_file, console_name):
    """
    Parse a No-Intro DAT file and extract US-only games.
    """
    print(f"Parsing {dat_file}...")

    try:
        tree = ET.parse(dat_file)
        root = tree.getroot()
    except ET.ParseError as e:
        print(f"Error parsing XML: {e}")
        return []

    games = []

    # Find all game entries
    for game in root.findall('.//game'):
        name = game.get('name', '')
        description = game.find('description')
        year = game.find('year')
        publisher = game.find('publisher')

        if not name:
            continue

        # Use description if available, otherwise use name
        game_title = description.text if description is not None and description.text else name

        # Filter for US releases only
        if not is_us_release(game_title):
            continue

        # Skip unwanted versions
        if should_exclude(game_title):
            continue

        games.append({
            'Filename': name,
            'Game Name': game_title,
            'Year': year.text if year is not None and year.text else '',
            'Publisher': publisher.text if publisher is not None and publisher.text else '',
            'Console': console_name,
            'Selected': ''
        })

    return games

def create_filtered_dat(original_dat, output_dat, us_games):
    """
    Create a new DAT file containing only US games.
    """
    try:
        tree = ET.parse(original_dat)
        root = tree.getroot()
    except ET.ParseError:
        print("Could not create filtered DAT file")
        return

    # Get set of US game filenames for quick lookup
    us_filenames = set(game['Filename'] for game in us_games)

    # Remove non-US games
    for game in list(root.findall('.//game')):
        name = game.get('name', '')
        if name not in us_filenames:
            root.remove(game)

    # Update header description
    header = root.find('.//header/description')
    if header is not None:
        header.text = header.text + ' (US Only - Filtered)'

    # Write filtered DAT
    tree.write(output_dat, encoding='utf-8', xml_declaration=True)
    print(f"Created filtered DAT: {output_dat}")

def main():
    if len(sys.argv) < 3:
        print("Usage: python parse_nointro_dat.py <dat_file> <console_name>")
        print("\nExamples:")
        print("  python parse_nointro_dat.py NES.dat 'NES'")
        print("  python parse_nointro_dat.py SNES.dat 'SNES'")
        print("\nThis will create:")
        print("  - An Excel file with US-only games")
        print("  - A filtered DAT file for ROM managers")
        sys.exit(1)

    dat_file = sys.argv[1]
    console_name = sys.argv[2]

    if not Path(dat_file).exists():
        print(f"Error: DAT file '{dat_file}' not found")
        sys.exit(1)

    # Parse the DAT file
    games = parse_nointro_dat(dat_file, console_name)

    if not games:
        print("No US games found in DAT file")
        sys.exit(1)

    # Create DataFrame
    df = pd.DataFrame(games)
    df = df.sort_values('Game Name')

    print(f"\nFound {len(df)} US-released {console_name} games")

    # Save to Excel
    excel_file = f'{console_name.lower()}_us_games.xlsx'
    df.to_excel(excel_file, index=False, sheet_name=f'{console_name} US Games')
    print(f"Saved to {excel_file}")

    # Create filtered DAT file
    filtered_dat = f'{console_name.lower()}_us_only.dat'
    create_filtered_dat(dat_file, filtered_dat, games)

    # Show sample
    print(f"\nFirst 10 games:")
    print(df.head(10)[['Game Name', 'Year', 'Publisher']].to_string(index=False))

    print(f"\n{'='*60}")
    print("Files created:")
    print(f"  1. {excel_file} - For manual selection")
    print(f"  2. {filtered_dat} - For ROM managers (Batocera, etc.)")
    print(f"{'='*60}")

if __name__ == '__main__':
    main()
