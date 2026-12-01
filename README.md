# SIH26064 — HTML + Flask Pattern Lineage Explorer

## Run
1. Install Python 3.10+.
2. Open this folder in terminal.
3. Run `pip install -r requirements.txt`.
4. Run `python app.py`.
5. Open `http://127.0.0.1:5000`.

## Features
- HTML/CSS/JavaScript responsive frontend.
- Flask backend with upload validation and JSON API.
- Image preprocessing to 256×256 and light Gaussian denoising.
- 128-bin normalized HSV histogram.
- K-Means dominant colour palette.
- Canny edge density, contour geometry and texture descriptors.
- Single, complete, average and Ward hierarchical linkage.
- Dendrogram, PCA feature-space chart, cluster assignments and CSV export.

## Modules
`app.py`, `modules/preprocessing.py`, `modules/feature_extraction.py`, `modules/clustering.py`, `modules/visualization.py`, `templates/index.html`, `static/style.css`, `static/app.js`.

## Research caution
Clusters represent visual similarity, not verified historical lineage. Use documented, licensed images and expert validation. Included examples are synthetic software-test patterns.
