#!/bin/bash
# Script to download No-Intro DAT files for NES and SNES
# These are commonly available from various sources

echo "Searching for No-Intro DAT files for NES and SNES..."
echo ""
echo "No-Intro DAT files can be obtained from:"
echo "1. Official No-Intro website: https://datomatic.no-intro.org/"
echo "2. Archive.org No-Intro collections"
echo "3. ROM management tool websites"
echo ""
echo "Looking for alternative sources..."

# Try to find DAT files from common sources
# Archive.org often hosts No-Intro sets

# Search for NES DAT
echo ""
echo "Attempting to locate NES (Nintendo Entertainment System) DAT..."
curl -s "https://archive.org/download/no-intro-romsets/Nintendo%20-%20Nintendo%20Entertainment%20System%20%28Headered%29%20%282021-03-03%29.zip" -o "nes_temp.zip" 2>/dev/null && echo "Found NES archive" || echo "Direct download not available"

# Search for SNES DAT
echo ""
echo "Attempting to locate SNES (Super Nintendo Entertainment System) DAT..."
curl -s "https://archive.org/download/no-intro-romsets/Nintendo%20-%20Super%20Nintendo%20Entertainment%20System%20%282021-03-03%29.zip" -o "snes_temp.zip" 2>/dev/null && echo "Found SNES archive" || echo "Direct download not available"

echo ""
echo "============================================"
echo "RECOMMENDED APPROACH:"
echo "============================================"
echo ""
echo "1. Visit https://datomatic.no-intro.org/"
echo "2. Download the latest DAT files for:"
echo "   - Nintendo - Nintendo Entertainment System"
echo "   - Nintendo - Super Nintendo Entertainment System"
echo ""
echo "3. Place the DAT files in this directory"
echo ""
echo "4. Run the parsing script (coming next) to filter US-only games"
echo ""
echo "Alternatively, you can try these community sources:"
echo "- Internet Archive: https://archive.org/details/no-intro-romsets"
echo "- Retool tool: https://github.com/unexpectedpanda/retool"
echo ""
