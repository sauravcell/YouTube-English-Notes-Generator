"""
Test script for the exporter module.

How to use:
1. Make sure you have a summary file (.summary.md or .md)
2. Run: python test_exporter.py
3. Select a file to export
"""

from pathlib import Path
from modules.exporter import export_notes


def find_summary_files():
    """Find all summary/markdown files."""
    downloads_path = Path("downloads")
    
    if not downloads_path.exists():
        return []
    
    # Look for .md or .summary.md files
    md_files = list(downloads_path.glob("*.md"))
    md_files.extend(downloads_path.glob("*.summary.md"))
    
    return sorted(md_files)


def test_export():
    """Test the export function."""
    print("\n" + "="*60)
    print("EXPORTER MODULE TEST")
    print("="*60)
    
    # Step 1: Find summary files
    print("\nSearching for summary files...")
    summary_files = find_summary_files()
    
    if not summary_files:
        print("✗ No summary files found in downloads/ folder.")
        print("  Please create a summary first using test_summarizer.py")
        return
    
    # Step 2: Display available files
    print(f"\nFound {len(summary_files)} summary file(s):")
    for i, file in enumerate(summary_files, 1):
        file_size = file.stat().st_size / 1024  # Size in KB
        print(f"  {i}. {file.name} ({file_size:.1f} KB)")
    
    # Step 3: Let user select a file
    print("\nSelect a file to export:")
    print("  (Enter number, or 'q' to quit)")
    choice = input("Choice: ").strip().lower()
    
    if choice == 'q':
        print("Cancelled.")
        return
    
    try:
        file_index = int(choice) - 1
        if file_index < 0 or file_index >= len(summary_files):
            print("✗ Invalid selection.")
            return
        
        selected_file = summary_files[file_index]
        
    except ValueError:
        print("✗ Invalid input. Please enter a number.")
        return
    
    # Step 4: Read the file
    print(f"\nReading file: {selected_file.name}")
    try:
        with open(selected_file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        if not content.strip():
            print("✗ File is empty.")
            return
        
    except Exception as e:
        print(f"✗ Error reading file: {e}")
        return
    
    # Step 5: Ask for export formats
    print("\nSelect formats to export:")
    print("  1. All formats (TXT, MD, PDF)")
    print("  2. TXT only")
    print("  3. MD only")
    print("  4. PDF only")
    print("  5. TXT + MD")
    print("  6. TXT + PDF")
    print("  7. MD + PDF")
    print("\n  (Press Enter for default: All formats)")
    
    format_choice = input("Choice (1-7): ").strip()
    format_map = {
        "1": ["txt", "md", "pdf"],
        "2": ["txt"],
        "3": ["md"],
        "4": ["pdf"],
        "5": ["txt", "md"],
        "6": ["txt", "pdf"],
        "7": ["md", "pdf"]
    }
    formats = format_map.get(format_choice, ["txt", "md", "pdf"])
    
    # Step 6: Get output path
    base_name = selected_file.stem.replace('.summary', '')
    output_path = selected_file.parent / base_name
    print(f"\nOutput path: {output_path}")
    print("  (Press Enter to use default, or type custom path)")
    custom_path = input("Custom path: ").strip()
    if custom_path:
        output_path = Path(custom_path)
    
    # Step 7: Export
    print(f"\n{'='*60}")
    print("EXPORTING FILES")
    print(f"{'='*60}")
    print(f"Input: {selected_file.name}")
    print(f"Formats: {', '.join(formats).upper()}")
    print(f"Output: {output_path}")
    print(f"{'='*60}\n")
    
    try:
        results = export_notes(
            notes_content=content,
            output_path=str(output_path),
            formats=formats,
            title=base_name
        )
        
        # Display results
        print("\n" + "="*60)
        print("EXPORT RESULTS")
        print("="*60)
        print("Successfully created files:")
        for format_type, file_path in results.items():
            file_size = Path(file_path).stat().st_size / 1024
            print(f"  ✓ {format_type.upper()}: {file_path} ({file_size:.1f} KB)")
        print("="*60)
        
        print("\n" + "="*60)
        print("Test complete!")
        print("="*60 + "\n")
        
    except Exception as e:
        print(f"\n✗ Error during export: {e}")
        print("\nPossible reasons:")
        print("  - PDF library not installed (for PDF export)")
        print("  - Invalid file path")
        print("  - Permission issues")


if __name__ == "__main__":
    test_export()

