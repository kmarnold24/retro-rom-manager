# Retro Gaming ROM Manager

A comprehensive toolkit for managing arcade and console ROM collections, with filtering, selection, and deployment tools for Batocera and other retro gaming platforms.

## Features

### 🕹️ FBNeo Arcade ROMs
- Parse 3,511+ parent arcade games (no clones)
- Filter by hardware (CPS1/2/3, Cave, Toaplan, Neo Geo, etc.)
- Excel-based selection system
- Automated ROM copying from your collection

### 🎮 NES & SNES ROMs
- Parse No-Intro DAT files
- Filter for US-only releases
- Exclude prototypes, betas, unlicensed games
- Generate filtered DATs for ROM managers
- Batocera-ready output

## Quick Start

### Prerequisites

```bash
# Create virtual environment (one time)
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate

# Install dependencies
pip install pandas openpyxl
```

### FBNeo Arcade Games

```bash
# 1. Download game list (if needed)
curl -s https://raw.githubusercontent.com/libretro/fbneo/master/gamelist.txt -o gamelist.txt

# 2. Parse and create Excel
python parse_fbneo.py

# 3. Open fbneo_arcade_games.xlsx and mark games in "Selected" column

# 4. Copy selected ROMs
python copy_selected_roms.py /path/to/your/roms /path/to/output
```

See [README.md](README.md) for detailed arcade instructions.

### NES & SNES Games

```bash
# 1. Get No-Intro DAT files from:
#    - https://datomatic.no-intro.org/
#    - Or use ./get_nes_snes_dats.sh for guidance

# 2. Parse DAT files
python parse_nointro_dat.py "Nintendo - NES.dat" "NES"
python parse_nointro_dat.py "Nintendo - SNES.dat" "SNES"

# 3. Use filtered DAT files with ROM managers or deploy to Batocera
```

See [NES_SNES_README.md](NES_SNES_README.md) for detailed console instructions.

## Project Structure

```
.
├── README_MAIN.md              # This file
├── README.md                   # FBNeo arcade guide
├── NES_SNES_README.md         # NES/SNES guide
│
├── parse_fbneo.py             # Parse FBNeo game list
├── parse_nointro_dat.py       # Parse No-Intro DAT files
├── copy_selected_roms.py      # Copy selected ROMs
├── get_nes_snes_dats.sh       # DAT file sources guide
│
├── .gitignore                 # Git ignore rules
└── venv/                      # Python virtual environment
```

## What Gets Created

### FBNeo Arcade
- `fbneo_arcade_games.xlsx` - 3,511 parent arcade games
- `gamelist.txt` - Source data (10MB)
- `arcade_only.dat` - Official FBNeo DAT

### NES/SNES
- `nes_us_games.xlsx` - ~700-800 US NES games
- `snes_us_games.xlsx` - ~720-750 US SNES games
- `nes_us_only.dat` - Filtered DAT for ROM managers
- `snes_us_only.dat` - Filtered DAT for ROM managers

## Supported Systems

### Arcade
- ✅ All FBNeo-supported arcade hardware
- ✅ CPS-1, CPS-2, CPS-3 (88 games)
- ✅ Cave (27 games - DoDonPachi, Mushihime-Sama, etc.)
- ✅ Toaplan (26 games - Snow Bros, Twin Cobra, etc.)
- ✅ Neo Geo, Sega, Konami, Capcom, and more

### Consoles
- ✅ Nintendo Entertainment System (NES)
- ✅ Super Nintendo Entertainment System (SNES)

## Filtering Features

### Arcade
- Parent ROMs only (no clones/variants)
- Console games excluded (MSX, Genesis, etc.)
- Hardware-based filtering available
- Status indicators (working, debug, non-working)

### NES/SNES
- USA releases only
- World releases included (universal compatibility)
- Excludes: prototypes, betas, demos, unlicensed, hacks
- Region-locked filtering
- 1G1R (One Game One ROM) compatible

## ROM Management Workflow

### Method 1: Excel Selection (Recommended for Beginners)
1. Open Excel file
2. Review games
3. Mark desired games in "Selected" column
4. Run copy script
5. Deploy to your device

### Method 2: DAT File + ROM Manager (Advanced)
1. Use filtered DAT with ClrMamePro or RomCenter
2. Verify/rebuild ROM set
3. Deploy verified ROMs

### Method 3: Direct Deployment
1. Use filtered DAT as reference
2. Copy matching ROMs directly to Batocera

## Batocera Integration

### Deploy via Network
```bash
# Arcade
scp arcade_roms/*.zip root@batocera:/userdata/roms/fbneo/

# NES
scp nes_roms/*.nes root@batocera:/userdata/roms/nes/

# SNES
scp snes_roms/*.sfc root@batocera:/userdata/roms/snes/
```

### Update Game Lists
In Batocera: START → Game Settings → Update Gamelists

## Data Sources

### Official
- [FBNeo GitHub](https://github.com/libretro/fbneo) - Arcade game lists
- [No-Intro](https://datomatic.no-intro.org/) - Console DAT files
- [Libretro Docs](https://docs.libretro.com/library/fbneo/) - FBNeo documentation

### Community
- [Arcade Database](http://adb.arcadeitalia.net/) - Game information
- [MAME Database](https://www.progettosnaps.net/) - Cross-reference
- [Retool](https://github.com/unexpectedpanda/retool) - Advanced filtering

## Statistics

- **FBNeo Arcade:** 3,511 parent games
- **NES (USA):** ~700-800 games
- **SNES (USA):** ~720-750 games
- **CPS Games:** 88 (CPS-1/2/3 combined)
- **Cave Games:** 27 shmups
- **Toaplan Games:** 26 classics

## Requirements

- Python 3.8+
- pandas
- openpyxl
- Internet connection (for downloading source files)

## Contributing

This is a personal ROM management toolkit. Feel free to:
- Fork and customize for your needs
- Add support for other systems
- Improve filtering logic
- Add additional data sources

## License

Scripts are provided as-is for personal use. ROM files and DAT files are subject to their respective copyrights and licenses.

## Disclaimer

This toolkit is for managing legally obtained ROM files. Users are responsible for ensuring they have the legal right to use any ROM files. The scripts only help organize and filter metadata - they do not provide or distribute ROM files.

## Troubleshooting

### Virtual Environment Issues
```bash
# Recreate if needed
rm -rf venv
python3 -m venv venv
source venv/bin/activate
pip install pandas openpyxl
```

### DAT File Parsing Errors
- Ensure DAT file is valid XML
- Check for No-Intro format compatibility
- Try opening in text editor to verify structure

### ROM Not Found
- Verify filename matches exactly (case-sensitive)
- Check file extensions (.zip for arcade, .nes/.sfc for consoles)
- Ensure source directory path is correct

## Support

For issues with:
- **FBNeo:** Check [FBNeo GitHub Issues](https://github.com/libretro/fbneo/issues)
- **Batocera:** Check [Batocera Wiki](https://wiki.batocera.org/)
- **No-Intro DATs:** Check [No-Intro Forums](https://forum.no-intro.org/)
