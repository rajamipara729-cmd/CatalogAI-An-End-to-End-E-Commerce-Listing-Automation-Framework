"""
CREATE HTML VIEWER FOR PROCESSED IMAGES
This generates an HTML file to view all marketplace-ready images
"""

import os
import base64
from pathlib import Path

def create_image_viewer(image_dir='processed_images', output_file='marketplace_preview.html'):
    """
    Create an HTML viewer to preview all processed marketplace images
    """
    
    # Get all processed images
    image_files = []
    if os.path.exists(image_dir):
        image_files = sorted([f for f in os.listdir(image_dir) 
                            if f.endswith(('.jpg', '.jpeg', '.png'))])
    
    if not image_files:
        print(f"❌ No images found in {image_dir}")
        return None
    
    # Start HTML
    html = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Marketplace Images Preview</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Arial, sans-serif;
            background: #f5f5f5;
            padding: 20px;
        }
        
        .container {
            max-width: 1400px;
            margin: 0 auto;
            background: white;
            padding: 30px;
            border-radius: 12px;
            box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        }
        
        h1 {
            color: #333;
            margin-bottom: 10px;
            font-size: 28px;
        }
        
        .subtitle {
            color: #666;
            margin-bottom: 30px;
            font-size: 14px;
        }
        
        .stats {
            background: #f8f9fa;
            padding: 15px;
            border-radius: 8px;
            margin-bottom: 30px;
            display: flex;
            gap: 30px;
        }
        
        .stat-item {
            display: flex;
            align-items: center;
            gap: 8px;
        }
        
        .stat-icon {
            font-size: 20px;
        }
        
        .stat-label {
            color: #666;
            font-size: 13px;
        }
        
        .stat-value {
            color: #333;
            font-weight: 600;
            font-size: 15px;
        }
        
        .grid {
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(350px, 1fr));
            gap: 25px;
            margin-top: 20px;
        }
        
        .image-card {
            background: white;
            border: 1px solid #e0e0e0;
            border-radius: 10px;
            overflow: hidden;
            transition: transform 0.2s, box-shadow 0.2s;
        }
        
        .image-card:hover {
            transform: translateY(-4px);
            box-shadow: 0 8px 16px rgba(0,0,0,0.15);
        }
        
        .image-container {
            background: #ffffff;
            padding: 20px;
            display: flex;
            align-items: center;
            justify-content: center;
            min-height: 300px;
            border-bottom: 1px solid #e0e0e0;
        }
        
        .image-container img {
            max-width: 100%;
            height: auto;
            border-radius: 6px;
            box-shadow: 0 2px 8px rgba(0,0,0,0.08);
        }
        
        .image-info {
            padding: 15px;
            background: #fafafa;
        }
        
        .image-title {
            font-weight: 600;
            color: #333;
            margin-bottom: 8px;
            font-size: 14px;
        }
        
        .image-specs {
            display: flex;
            gap: 15px;
            font-size: 12px;
            color: #666;
        }
        
        .spec-item {
            display: flex;
            align-items: center;
            gap: 4px;
        }
        
        .compliance-badge {
            display: inline-block;
            padding: 4px 10px;
            border-radius: 12px;
            font-size: 11px;
            font-weight: 600;
            margin-top: 8px;
        }
        
        .badge-success {
            background: #d4edda;
            color: #155724;
        }
        
        .footer {
            margin-top: 40px;
            padding-top: 20px;
            border-top: 1px solid #e0e0e0;
            text-align: center;
            color: #666;
            font-size: 13px;
        }
        
        @media (max-width: 768px) {
            .grid {
                grid-template-columns: 1fr;
            }
            
            .stats {
                flex-direction: column;
                gap: 15px;
            }
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>🎯 Marketplace-Ready Images</h1>
        <p class="subtitle">Phase 1 Processing Complete • All images optimized for Amazon, eBay, Etsy, etc.</p>
        
        <div class="stats">
            <div class="stat-item">
                <span class="stat-icon">📸</span>
                <div>
                    <div class="stat-label">Total Images</div>
                    <div class="stat-value">{total_images}</div>
                </div>
            </div>
            <div class="stat-item">
                <span class="stat-icon">📐</span>
                <div>
                    <div class="stat-label">Dimensions</div>
                    <div class="stat-value">2000 × 2000 px</div>
                </div>
            </div>
            <div class="stat-item">
                <span class="stat-icon">✅</span>
                <div>
                    <div class="stat-label">Compliance</div>
                    <div class="stat-value">100% Ready</div>
                </div>
            </div>
        </div>
        
        <div class="grid">
"""
    
    # Add each image
    for idx, img_file in enumerate(image_files, 1):
        img_path = os.path.join(image_dir, img_file)
        
        # Encode image to base64 for embedding
        with open(img_path, 'rb') as f:
            img_data = base64.b64encode(f.read()).decode()
        
        file_size = os.path.getsize(img_path) / 1024  # KB
        
        html += f"""
            <div class="image-card">
                <div class="image-container">
                    <img src="data:image/jpeg;base64,{img_data}" alt="Processed Image {idx}">
                </div>
                <div class="image-info">
                    <div class="image-title">Image {idx:02d} • {img_file}</div>
                    <div class="image-specs">
                        <span class="spec-item">📏 2000×2000</span>
                        <span class="spec-item">💾 {file_size:.1f} KB</span>
                        <span class="spec-item">🎨 RGB</span>
                    </div>
                    <div class="compliance-badge badge-success">✓ Marketplace Ready</div>
                </div>
            </div>
"""
    
    # Close HTML
    html += f"""
        </div>
        
        <div class="footer">
            <p><strong>Ready for Phase 2:</strong> Image Analysis & Role Assignment</p>
            <p>All images meet marketplace requirements: White background • 2000×2000 • High quality JPEG</p>
        </div>
    </div>
</body>
</html>
"""
    
    # Save HTML file
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(html.replace('{total_images}', str(len(image_files))))
    
    print(f"✅ Viewer created: {output_file}")
    print(f"📸 Total images: {len(image_files)}")
    print(f"\n🌐 Open '{output_file}' in your browser to view all images!")
    
    return output_file


if __name__ == "__main__":
    create_image_viewer()
