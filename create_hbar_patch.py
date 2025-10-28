#!/usr/bin/env python3
"""
Create a patched version of NewCMMath with horizontal bar for U+210F (ℏ)
Supports three weights: Regular, Book, Bold
"""

import fontforge
import sys
import os

# Font weight configurations
WEIGHT_CONFIG = {
    'Regular': {
        'input': 'ncm/NewCMMath-Regular.sfd',
        'bar_thickness': 40,
        'suffix': 'Regular'
    },
    'Book': {
        'input': 'ncm/NewCMMath-Book.sfd',
        'bar_thickness': 47,
        'suffix': 'Book'
    },
    'Bold': {
        'input': 'ncm/NewCMMath-Bold.sfd',
        'bar_thickness': 70,
        'suffix': 'Bold'
    }
}

def create_hbar_patch(weight_name):
    """Create h-bar patch for specified weight"""

    if weight_name not in WEIGHT_CONFIG:
        print(f"Error: Unknown weight '{weight_name}'")
        print(f"Available weights: {', '.join(WEIGHT_CONFIG.keys())}")
        return False

    config = WEIGHT_CONFIG[weight_name]
    input_sfd = config['input']
    bar_thickness = config['bar_thickness']

    if not os.path.exists(input_sfd):
        print(f"Error: Input file not found: {input_sfd}")
        return False

    print(f"\n{'='*60}")
    print(f"Processing {weight_name} weight")
    print(f"  Input: {input_sfd}")
    print(f"  Bar thickness: {bar_thickness}")
    print(f"{'='*60}\n")

    # Open font
    font = fontforge.open(input_sfd)
    
    # Access glyph by name instead of unicode
    original_glyph = font["uni210F"]

    original_width = original_glyph.width

    print(f"Original glyph: {original_glyph.glyphname}, width={original_width}")

    # Step 1: Create temp glyph for h without diagonal bar
    temp_h = font.createChar(-1, "temp_h")
    # Copy contour from original to temp
    for contour in original_glyph.foreground:
        temp_h.foreground += contour
    temp_h.width = original_width

    # Get all points
    layer = temp_h.foreground
    all_points = []
    for contour in layer:
        for point in contour:
            all_points.append({
                'x': point.x,
                'y': point.y,
                'on_curve': point.on_curve
            })
    
    print(f"Original: {len(all_points)} points")
    
    # Remove diagonal bar points
    def should_remove(x, y):
        if 65 <= x <= 160 and 390 <= y <= 485:
            return True
        if 245 <= x <= 420 and 490 <= y <= 630:
            return True
        return False
    
    kept_points = [p for p in all_points if not should_remove(p['x'], p['y'])]
    removed = len(all_points) - len(kept_points)
    print(f"Removed {removed} points, kept {len(kept_points)} points")
    
    # Rebuild temp_h
    temp_h.clear()
    pen = temp_h.glyphPen()
    
    if kept_points:
        pen.moveTo((kept_points[0]['x'], kept_points[0]['y']))
    
        i = 1
        while i < len(kept_points):
            p = kept_points[i]
    
            if p['on_curve']:
                pen.lineTo((p['x'], p['y']))
                i += 1
            else:
                off_curve = []
                while i < len(kept_points) and not kept_points[i]['on_curve']:
                    off_curve.append((kept_points[i]['x'], kept_points[i]['y']))
                    i += 1
    
                if i < len(kept_points):
                    endpoint = (kept_points[i]['x'], kept_points[i]['y'])
    
                    # Always use curveTo for cubic curves (which is what these fonts use)
                    if len(off_curve) == 2:
                        pen.curveTo(off_curve[0], off_curve[1], endpoint)
                    elif len(off_curve) == 1:
                        # Use curveTo with the control point duplicated
                        pen.curveTo(off_curve[0], off_curve[0], endpoint)
                    else:
                        # For more than 2 off-curve points, use the first two
                        pen.curveTo(off_curve[0], off_curve[1], endpoint)
    
                    i += 1
    
        pen.closePath()
    
    pen = None
    
    # Step 2: Create temp glyph for horizontal bar with rounded ends
    temp_bar = font.createChar(-1, "temp_bar")
    pen = temp_bar.glyphPen()
    
    bar_y = 520
    # Use bar_thickness from config
    bar_left = 80
    bar_right = 400
    radius = bar_thickness // 2  # 圆角半径 = 横线高度的一半，形成胶囊形状
    
    # Start from bottom-left, moving clockwise with rounded corners
    # Bottom-left corner
    pen.moveTo((bar_left + radius, bar_y - bar_thickness//2))
    
    # Bottom edge
    pen.lineTo((bar_right - radius, bar_y - bar_thickness//2))
    
    # Bottom-right rounded corner
    pen.curveTo(
        (bar_right - radius//2, bar_y - bar_thickness//2),
        (bar_right, bar_y - bar_thickness//2 + radius//2),
        (bar_right, bar_y - bar_thickness//2 + radius)
    )
    
    # Right edge
    pen.lineTo((bar_right, bar_y + bar_thickness//2 - radius))
    
    # Top-right rounded corner
    pen.curveTo(
        (bar_right, bar_y + bar_thickness//2 - radius//2),
        (bar_right - radius//2, bar_y + bar_thickness//2),
        (bar_right - radius, bar_y + bar_thickness//2)
    )
    
    # Top edge
    pen.lineTo((bar_left + radius, bar_y + bar_thickness//2))
    
    # Top-left rounded corner
    pen.curveTo(
        (bar_left + radius//2, bar_y + bar_thickness//2),
        (bar_left, bar_y + bar_thickness//2 - radius//2),
        (bar_left, bar_y + bar_thickness//2 - radius)
    )
    
    # Left edge
    pen.lineTo((bar_left, bar_y - bar_thickness//2 + radius))
    
    # Bottom-left rounded corner
    pen.curveTo(
        (bar_left, bar_y - bar_thickness//2 + radius//2),
        (bar_left + radius//2, bar_y - bar_thickness//2),
        (bar_left + radius, bar_y - bar_thickness//2)
    )
    
    pen.closePath()
    
    pen = None
    
    # Step 3: Merge into original glyph
    original_glyph.clear()
    # Copy temp_h contours
    for contour in temp_h.foreground:
        original_glyph.foreground += contour
    # Copy temp_bar contours
    for contour in temp_bar.foreground:
        original_glyph.foreground += contour
    original_glyph.width = original_width
    
    print(f"Before merge: {len(original_glyph.foreground)} contours")
    
    # Correct direction first - all outer contours clockwise, inner counter-clockwise
    original_glyph.correctDirection()
    
    # Now remove overlap - this will merge overlapping areas
    original_glyph.removeOverlap()
    
    print(f"After merge: {len(original_glyph.foreground)} contours")
    
    # Cleanup
    font.removeGlyph("temp_h")
    font.removeGlyph("temp_bar")
    
    # Update metadata
    suffix = config['suffix']
    # All weights should share the same family name
    font.familyname = "New Computer Modern Math hbar-patch"
    # But have different font names and full names
    font.fontname = f"NewCMMath{suffix}hbarpatch"
    font.fullname = f"New Computer Modern Math {suffix} hbar-patch"
    font.version = "7.0.4-hbar-patch"
        
    # Update copyright notice to include modification credit
    # Keep original copyright and add modification notice
    original_copyright = font.copyright if font.copyright else ""
    if "Modified by" not in original_copyright:
        modification_notice = "\n\nModified by Uwni 2025: Added horizontal bar variant for U+210F"
        font.copyright = original_copyright + modification_notice
    
    # Remove other glyphs - keep only uni210F
    glyphs_to_remove = [g.glyphname for g in font.glyphs() if g.glyphname != "uni210F"]
    for gname in glyphs_to_remove:
        font.removeGlyph(gname)
    
    # Save
    output_sfd = f"NewCMMath-{suffix}-hbar-patch.sfd"
    output_otf = f"NewCMMath-{suffix}-hbar-patch.otf"
    
    font.save(output_sfd)
    font.generate(output_otf)
    
    print(f"\n✓ Generated {output_otf}")
    font.close()
    
    return True


def main():
    """Main function to process all weights or a specific weight"""
    if len(sys.argv) > 1:
        weight = sys.argv[1]
        
        # Check if user wants to process all weights
        if weight.lower() == 'all':
            # Process all weights
            print("Processing all weights...")
            success_count = 0
            for w in WEIGHT_CONFIG.keys():
                if create_hbar_patch(w):
                    success_count += 1
            
            print(f"\n{'='*60}")
            print(f"Completed: {success_count}/{len(WEIGHT_CONFIG)} weights processed successfully")
            print(f"{'='*60}\n")
            sys.exit(0 if success_count == len(WEIGHT_CONFIG) else 1)
        
        # Process specific weight
        if weight not in WEIGHT_CONFIG:
            print(f"Error: Unknown weight '{weight}'")
            print(f"Available weights: {', '.join(WEIGHT_CONFIG.keys())} or 'all'")
            sys.exit(1)
        success = create_hbar_patch(weight)
        sys.exit(0 if success else 1)
    else:
        # No argument provided - show usage
        print("Usage: python3 create_hbar_patch.py [weight]")
        print(f"  weight: {', '.join(WEIGHT_CONFIG.keys())} or 'all'")
        print("\nExample:")
        print("  python3 create_hbar_patch.py Regular  # Process Regular weight only")
        print("  python3 create_hbar_patch.py all      # Process all weights")
        sys.exit(1)


if __name__ == "__main__":
    main()
    