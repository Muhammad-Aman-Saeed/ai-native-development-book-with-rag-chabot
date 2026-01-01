import sys
import os
sys.path.insert(0, os.path.join(os.getcwd(), 'src'))

from pathlib import Path
from src.scripts.index_content import process_mdx_file, index_single_content

# Set the source path
source_path = Path('../frontend/docs')

# Find all MDX and MD files in the docs directory
mdx_files = list(source_path.rglob('*.mdx')) + list(source_path.rglob('*.md'))

print(f'Found {len(mdx_files)} files to process')

# Process each file
for i, file_path in enumerate(mdx_files):
    try:
        print(f'Processing file {i+1}: {file_path}')
        content_data = process_mdx_file(file_path)
        index_single_content(content_data)
        print(f'Successfully processed: {content_data["title"]}')
    except Exception as e:
        print(f'Error processing file {file_path}: {e}')
        import traceback
        traceback.print_exc()
        continue

print('Indexing completed')