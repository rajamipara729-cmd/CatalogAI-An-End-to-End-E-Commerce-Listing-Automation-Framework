"""
PROCESS IMAGES WITH REMBG
Ready-to-use script for perfect background removal

BEFORE RUNNING:
pip install rembg pillow opencv-python numpy

Note: First run will download AI models (~100MB)
"""

from rembg_marketplace_processor import ProfessionalMarketplaceProcessor
from create_viewer import create_image_viewer
import os

def main():
    print("🎯 MARKETPLACE IMAGE PROCESSOR WITH AI")
    print("=" * 60)
    
    # Initialize with AI enabled
    processor = ProfessionalMarketplaceProcessor(
        output_dir='processed_images',
        use_ai=True  # Use rembg AI for perfect results
    )
    
    # Get images from my_products folder
    image_folder = 'my_products'
    
    if not os.path.exists(image_folder):
        print(f"\n❌ ERROR: '{image_folder}' folder not found!")
        print("\n📝 SETUP:")
        print(f"1. Create folder: {image_folder}")
        print(f"2. Add your product photos")
        print("3. Run this script")
        return
    
    # Get image files
    image_files = []
    for file in os.listdir(image_folder):
        if file.lower().endswith(('.jpg', '.jpeg', '.png', '.heic', '.heif')):
            full_path = os.path.join(image_folder, file)
            image_files.append(full_path)
    
    if not image_files:
        print(f"\n❌ No images found in '{image_folder}'")
        print("   Add JPG, PNG, or HEIC files")
        return
    
    # Show found images
    print(f"\n📸 Found {len(image_files)} images:")
    for i, img in enumerate(image_files, 1):
        print(f"   {i}. {os.path.basename(img)}")
    print()
    
    # Process
    print("⚙️  Processing with AI background removal...")
    print("   (First run will download models ~100MB)")
    print()
    
    results = processor.process_batch(image_files)
    
    # Check success
    successful = [r for r in results if r['success']]
    if not successful:
        print("\n❌ No images processed successfully!")
        return
    
    # Create viewer
    print("\n🌐 Creating preview...")
    create_image_viewer(
        image_dir='processed_images',
        output_file='marketplace_preview.html'
    )
    
    # Success!
    print("\n" + "=" * 60)
    print("✅ SUCCESS! PERFECT AMAZON-QUALITY IMAGES!")
    print("=" * 60)
    print()
    print("📂 Processed images:")
    for result in successful:
        filename = os.path.basename(result['output_path'])
        size_mb = result.get('file_size_mb', 0)
        method = result.get('method', 'Unknown')
        print(f"   ✓ {filename} ({size_mb:.2f}MB) - {method}")
    print()
    print("🌐 View: Double-click 'marketplace_preview.html'")
    print()
    print("✨ Features:")
    print("   ✓ AI background removal (perfect quality)")
    print("   ✓ Pure white background")
    print("   ✓ 2000×2000 pixels")
    print("   ✓ Perfectly centered")
    print("   ✓ Ready for Amazon/eBay/Etsy")
    print()
    print("=" * 60)

if __name__ == "__main__":
    main()
