# Image and Asset Optimization

## Guidelines for Optimized Images

### File Formats
- **SVG**: For vector graphics, icons, and diagrams
- **WebP**: For complex images (photographs, illustrations)
- **AVIF**: For next-generation image support (where available)
- **JPEG**: For photographs (with compression optimization)
- **PNG**: For images with transparency
- **GIF**: For simple animations only

### Optimization Techniques
- **Compression**: Use tools like ImageOptim, TinyPNG, or Squoosh
- **Responsive Images**: Use srcset for different screen sizes
- **Lazy Loading**: Implement lazy loading for images below the fold
- **CDN**: Serve images from a CDN for faster delivery

### Image Sizes
- **Small Icons**: 16x16, 32x32, 64x64
- **Medium Images**: 300x300, 600x400
- **Large Images**: 1200x630 (max width for most screens)
- **Hero Images**: 1920x1080 (with responsive fallbacks)

### File Size Limits
- **Icons**: < 5KB
- **Small Images**: < 100KB
- **Medium Images**: < 300KB
- **Large Images**: < 500KB

### Implementation
- Use modern image formats (WebP, AVIF) with fallbacks
- Implement proper loading strategies (lazy, eager)
- Use appropriate alt text for all images
- Implement proper aspect ratio boxes to prevent layout shift