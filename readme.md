# NewCMMath ℏ (h-bar) Patch

A FontForge-based patch that adds a horizontal bar variant of the Planck constant symbol (U+210F ℏ) to the New Computer Modern Math font family.

## Overview

This project modifies the New Computer Modern Math fonts to replace the diagonal-bar version of ℏ (U+210F) with a horizontal-bar variant, which is commonly preferred in physics and mathematics typesetting. The patch supports three font weights: **Regular**, **Book**, and **Bold**.

## Features

- 🔧 Automated glyph modification using FontForge scripting
- 📏 Weight-specific bar thickness for visual consistency
- 🎨 Rounded ends (capsule shape) for professional appearance
- 📦 Generates both `.sfd` (source) and `.otf` (OpenType font) files
- ⚡ Batch processing support for all weights

## Requirements

- **Python 3.x**
- **FontForge** with Python bindings

## Usage

### Process a Single Weight

```bash
python3 create_hbar_patch.py Regular
python3 create_hbar_patch.py Book
python3 create_hbar_patch.py Bold
```

### Process All Weights

```bash
python3 create_hbar_patch.py all
```

## Output Files

The script generates the following files for each weight:

- `NewCMMath-{Weight}-hbar-patch.sfd` - FontForge source file
- `NewCMMath-{Weight}-hbar-patch.otf` - OpenType font file (ready to install)

Where `{Weight}` is one of: `Regular`, `Book`, or `Bold`.

## Technical Details

### Weight Configuration

| Weight  | Bar Thickness | Input File                  |
|---------|---------------|-----------------------------|
| Regular | 40 units      | `ncm/NewCMMath-Regular.sfd` |
| Book    | 47 units      | `ncm/NewCMMath-Book.sfd`    |
| Bold    | 70 units      | `ncm/NewCMMath-Bold.sfd`    |

### Processing Steps

1. **Load Original Glyph**: Extracts the h-bar glyph (U+210F) from the source font
2. **Remove Diagonal Bar**: Filters out points in the diagonal bar region
3. **Create Horizontal Bar**: Generates a new capsule-shaped horizontal bar with rounded ends
4. **Merge Contours**: Combines the modified h and the new horizontal bar
5. **Optimize**: Corrects path direction and removes overlaps
6. **Generate Output**: Saves both source and binary font files

### Font Metadata

The patched fonts have the following metadata:
- **Family Name**: "New Computer Modern Math hbar-patch"
- **Font Name**: `NewCMMath{Weight}hbarpatch`
- **Full Name**: "New Computer Modern Math {Weight} hbar-patch"
- **Version**: "7.0.4-hbar-patch"
- **Copyright**: Original copyright retained with modification notice

## Project Structure

```
ncm-patch/
├── create_hbar_patch.py              # Main script
├── readme.md                         # This file
├── .gitignore                        # Git ignore rules
├── NewCMMath-Regular-hbar-patch.sfd  # Generated: Regular weight source
├── NewCMMath-Book-hbar-patch.sfd     # Generated: Book weight source
├── NewCMMath-Bold-hbar-patch.sfd     # Generated: Bold weight source
└── ncm/                              # Source fonts (not tracked)
    ├── NewCMMath-Regular.sfd
    ├── NewCMMath-Book.sfd
    ├── NewCMMath-Bold.sfd
    └── ... (other New CM fonts)
```

## Installation

After generating the `.otf` files, you can install them on your system:

**macOS:**
- Double-click the `.otf` file and click "Install Font"
- Or copy to `~/Library/Fonts/`

**Linux:**
- Copy to `~/.local/share/fonts/` or `/usr/local/share/fonts/`
- Run `fc-cache -f -v` to refresh font cache

**Windows:**
- Double-click the `.otf` file and click "Install"
- Or copy to `C:\Windows\Fonts\`

## License

This is a derivative work based on the New Computer Modern fonts. The original fonts are licensed under the GUST Font License (GFL). This modification maintains compatibility with the original license terms.

**Modification Credit**: Uwni, 2025

## Notes

- Only the U+210F glyph is modified and included in the output fonts
- All other glyphs are removed to create a minimal patch font
- The patch fonts are intended to be used alongside the original New Computer Modern Math fonts
- Bar positioning and thickness have been carefully calibrated for each weight to maintain visual harmony

## Troubleshooting

**Error: `fontforge` module not found**
- Ensure FontForge is installed with Python bindings
- On macOS, you may need to use: `/Applications/FontForge.app/Contents/MacOS/FontForge -script create_hbar_patch.py`

**Error: Input file not found**
- Ensure the `ncm/` directory contains the required `.sfd` files
- Download the New Computer Modern font sources from [GUST](http://www.gust.org.pl/projects/e-foundry/latin-modern)

## Contributing

Contributions are welcome! Feel free to open issues or submit pull requests for:
- Bug fixes
- Additional font weight support
- Improved glyph rendering
- Documentation improvements

---

**Created**: 2025  
**Author**: Uwni