# FBNeo Arcade ROM Manager

This toolkit helps you manage FBNeo arcade ROMs by providing an Excel spreadsheet of all arcade games (parent ROMs only) and a script to copy selected ROMs from your collection.

## Files Created

1. **fbneo_arcade_games.xlsx** - Excel file with 3,511 parent arcade games
2. **copy_selected_roms.py** - Script to find and copy selected ROMs
3. **gamelist.txt** - Source game list from FBNeo repository
4. **arcade_only.dat** - Arcade-only DAT file from FBNeo repository

## How to Use

### Step 1: Review and Select Games

1. Open `fbneo_arcade_games.xlsx` in Excel/LibreOffice/Numbers
2. Review the game list with columns:
   - **Filename** - ROM filename (without extension)
   - **Game Name** - Full game title with region info
   - **Year** - Release year
   - **Company** - Publisher/Developer
   - **Hardware** - Arcade hardware platform
   - **Status** - Game status (empty = working, D = debug only, NW = not working)
   - **Remarks** - Additional notes
   - **Selected** - Mark games you want to copy

3. In the **Selected** column, type any value (e.g., "x", "yes", "1") for games you want to copy

### Step 2: Copy Selected ROMs

Run the copy script:

```bash
source venv/bin/activate
python copy_selected_roms.py <source_directory> <destination_directory>
```

Example:
```bash
source venv/bin/activate
python copy_selected_roms.py ~/ROMs/FBNeo ~/ROMs/Selected
```

The script will:
- Read your Excel file
- Search for ROM files (.zip, .7z, .rar) in the source directory
- Copy found ROMs to the destination directory
- Generate a report of found and missing ROMs
- Create `missing_roms.txt` if any ROMs weren't found

## Data Sources

This project uses official FBNeo sources:

1. **Primary Source**: [FBNeo gamelist.txt](https://raw.githubusercontent.com/libretro/fbneo/master/gamelist.txt)
   - Complete list of all FBNeo-supported games
   - Filtered to arcade games only (excludes consoles like MSX, NES, SNES, etc.)
   - Parent ROMs only (no clones/variants)

2. **Secondary Source**: [FBNeo Arcade-only DAT](https://raw.githubusercontent.com/libretro/FBNeo/master/dats/FinalBurn%20Neo%20(ClrMame%20Pro%20XML%2C%20Arcade%20only).dat)
   - XML DAT file for ROM management tools
   - Contains detailed ROM information

## Additional Sources

For the most up-to-date information, you can also check:

**FBNeo Official Sources:**
- [FBNeo GitHub Repository](https://github.com/libretro/fbneo)
- [FBNeo Official Website](https://neo-source.com/)
- [Libretro FBNeo Documentation](https://docs.libretro.com/library/fbneo/)

**Other Arcade Databases:**
- [Arcade Database](http://adb.arcadeitalia.net/) - Detailed arcade game information
- [MAME Database](https://www.progettosnaps.net/) - Cross-reference compatibility
- [No-Intro DATs](https://datomatic.no-intro.org/) - ROM verification files

## Notes

- Only parent ROMs are included (no clones/regional variants)
- Console games are excluded (MSX, NES, SNES, Genesis, etc.)
- Total arcade games: 3,511
- ROM files typically use .zip format
- Some games may require BIOS files (Neo Geo, CPS, etc.)

## Troubleshooting

**ROMs not found?**
- Make sure ROM filenames match exactly (case-sensitive on some systems)
- Check that ROMs are in the correct format (.zip preferred)
- Verify the source directory path is correct

**Excel file shows all games as "not selected"?**
- This is normal - you need to manually mark games you want
- Edit the "Selected" column and add any value for games you want

**Script fails to run?**
- Make sure you activated the virtual environment: `source venv/bin/activate`
- Check that pandas and openpyxl are installed in the venv
