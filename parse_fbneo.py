#!/usr/bin/env python3
import re
import pandas as pd

# Console platforms to exclude (we only want arcade games)
EXCLUDE_HARDWARE = [
    'ZX Spectrum', 'MSX', 'NES / Famicom', 'SNES / Super Famicom',
    'Genesis / Mega Drive', 'Sega SG-1000', 'Colecovision',
    'PC Engine', 'Game Boy', 'Game Boy Color', 'Game Boy Advance',
    'Sega Master System', 'Sega Game Gear', 'Sega Mega-CD',
    'Sega 32X', 'Nintendo 64', 'PlayStation', 'Sega Saturn',
    'Atari 2600', 'Atari 5200', 'Atari 7800', 'Atari Lynx',
    'Amstrad CPC', 'Commodore 64', 'Vectrex', 'Supervision'
]

def parse_gamelist(filename):
    games = []

    with open(filename, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    # Find where the actual data starts (after the header)
    data_start = 0
    for i, line in enumerate(lines):
        if line.startswith('| name'):
            data_start = i + 2  # Skip header and separator line
            break

    for line in lines[data_start:]:
        if not line.strip() or not line.startswith('|'):
            continue

        # Split by pipe and clean up
        parts = [p.strip() for p in line.split('|')]
        if len(parts) < 9:
            continue

        name = parts[1]
        status = parts[2]
        full_name = parts[3]
        parent = parts[4]
        year = parts[5]
        company = parts[6]
        hardware = parts[7]
        remarks = parts[8]

        # Skip if it's a clone (has a parent)
        if parent:
            continue

        # Skip console games
        if any(console in hardware for console in EXCLUDE_HARDWARE):
            continue

        # Skip if name starts with console prefixes
        if name.startswith(('spec_', 'msx_', 'nes_', 'snes_', 'md_', 'sg1k_',
                           'pce_', 'gb_', 'gbc_', 'gba_', 'sms_', 'gg_',
                           'mcd_', 'n64_', 'psx_', 'sat_', 'a2600_', 'a5200_',
                           'a7800_', 'lynx_', 'cpc_', 'c64_', 'vec_', 'supvis_')):
            continue

        # Skip non-working games if desired
        # if 'NW' in status:
        #     continue

        games.append({
            'Filename': name,
            'Game Name': full_name,
            'Year': year,
            'Company': company,
            'Hardware': hardware,
            'Status': status,
            'Remarks': remarks,
            'Selected': ''  # Empty column for user to mark selections
        })

    return games

# Parse the game list
print("Parsing FBNeo game list...")
games = parse_gamelist('gamelist.txt')

# Create DataFrame
df = pd.DataFrame(games)

# Sort by game name
df = df.sort_values('Game Name')

print(f"Found {len(df)} parent arcade games")

# Save to Excel
output_file = 'fbneo_arcade_games.xlsx'
df.to_excel(output_file, index=False, sheet_name='Arcade Games')

print(f"Saved to {output_file}")
print(f"\nFirst 10 games:")
print(df.head(10)[['Filename', 'Game Name', 'Year']].to_string())
