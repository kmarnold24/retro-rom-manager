# NES & SNES US-Only ROM Filter for Batocera

This toolkit helps you create US-only ROM sets for NES and SNES to use with Batocera.

## Quick Start

### Step 1: Get No-Intro DAT Files

No-Intro maintains the most accurate DAT files for console ROMs. Get them from:

**Option 1: Official No-Intro (Recommended)**
- Visit: https://datomatic.no-intro.org/
- Download:
  - `Nintendo - Nintendo Entertainment System (Headered)` or `(Headerless)`
  - `Nintendo - Super Nintendo Entertainment System`

**Option 2: Archive.org**
- Search for "No-Intro" collections
- Look for recent dated releases (2024+)

**Option 3: Retool Tool**
- https://github.com/unexpectedpanda/retool
- Includes built-in DAT files and filtering

### Step 2: Filter for US Games

Once you have the DAT files, run the parser:

```bash
source venv/bin/activate

# For NES
python parse_nointro_dat.py "Nintendo - NES.dat" "NES"

# For SNES
python parse_nointro_dat.py "Nintendo - SNES.dat" "SNES"
```

This creates:
1. **Excel file** (`nes_us_games.xlsx`, `snes_us_games.xlsx`) - For review and manual selection
2. **Filtered DAT** (`nes_us_only.dat`, `snes_us_only.dat`) - For ROM verification tools

### Step 3: Use with Batocera

**Option A: Use the filtered DAT with a ROM manager**
1. Use ClrMamePro, RomCenter, or similar tool
2. Load the filtered DAT file (`nes_us_only.dat` or `snes_us_only.dat`)
3. Rebuild your ROM set using the DAT
4. Copy the resulting ROMs to Batocera

**Option B: Manual selection via Excel**
1. Open the Excel file
2. Mark desired games in the "Selected" column
3. Use the copy script (adapt `copy_selected_roms.py` for NES/SNES)

## Filtering Criteria

The parser filters games to include ONLY:
- ✅ Games with `(USA)` tag
- ✅ Games with `(World)` tag (universally compatible)
- ✅ Multi-region releases that include USA
- ✅ Licensed, official releases

The parser EXCLUDES:
- ❌ Europe/Japan/Other exclusive releases
- ❌ Unlicensed games
- ❌ Prototypes, Betas, Demos
- ❌ Hacks, Pirate versions
- ❌ Bad dumps

## Expected Results

**NES (USA):** ~700-800 games  
**SNES (USA):** ~720-750 games

These are the officially released games in the US market.

## Using Filtered DATs in Batocera

### Method 1: Direct Copy (Simple)
```bash
# Copy your verified US ROMs directly to Batocera
scp *.nes root@batocera:/userdata/roms/nes/
scp *.sfc root@batocera:/userdata/roms/snes/
```

### Method 2: ROM Manager (Advanced)
1. Use ClrMamePro or RomCenter
2. Load the filtered DAT (`nes_us_only.dat`)
3. Point to your ROM source
4. Rebuild/verify your set
5. Copy verified ROMs to Batocera

### Method 3: Retool (Automated)
```bash
# Retool can automatically filter and organize
retool --input /path/to/roms --output /path/to/filtered \
       --filter "USA" --include-world --no-unlicensed
```

## File Formats

**NES:**
- `.nes` - iNES format (most common)
- `.unf` - UNIF format (less common)
- Batocera uses `.nes` files

**SNES:**
- `.sfc` - Super Famicom/SNES ROM
- `.smc` - Super Magicom format (older)
- Batocera prefers `.sfc` files

## Recommended Tools

**ROM Verification:**
- ClrMamePro (Windows) - Industry standard
- RomCenter (Windows/Wine)
- Retool (Cross-platform, modern)

**ROM Management:**
- Retool - Best for 1G1R (1 Game 1 ROM) sets
- RomM - Web-based ROM manager
- Skraper - For artwork/metadata

## Advanced: Creating 1G1R Sets

If you want just ONE version of each game (recommended):

```bash
# Using Retool
retool --input roms/ --output 1g1r/ \
       --region-order "USA,World" \
       --no-bios --no-demos --no-unlicensed \
       --prefer-parent
```

This gives you the best single version of each game.

## Batocera Integration

After creating your filtered ROM set:

1. **Transfer to Batocera:**
   ```bash
   # Via network (replace with your Batocera IP)
   scp nes_roms/* root@192.168.1.xxx:/userdata/roms/nes/
   scp snes_roms/* root@192.168.1.xxx:/userdata/roms/snes/
   ```

2. **Update game list in Batocera:**
   - In Batocera, press START
   - Go to "Game Settings" → "Update Gamelists"

3. **Scrape metadata (optional):**
   - Batocera can auto-download box art and info
   - Or use Skraper before transferring

## Troubleshooting

**"No games found in DAT"**
- Make sure the DAT file is valid XML
- Check that it's a No-Intro formatted DAT
- Try opening the DAT in a text editor to verify format

**"Too many/too few games"**
- Adjust the filtering in `parse_nointro_dat.py`
- Check if you want World releases included
- Verify the DAT file is current

**"ROM doesn't work in Batocera"**
- Verify the ROM with the DAT file first
- Check file extension (.nes, .sfc)
- Some games may need specific emulator cores

## Additional Resources

- **No-Intro:** https://no-intro.org/
- **Batocera Wiki:** https://wiki.batocera.org/
- **Retool:** https://github.com/unexpectedpanda/retool
- **ClrMamePro:** https://mamedev.emulab.it/clrmamepro/
