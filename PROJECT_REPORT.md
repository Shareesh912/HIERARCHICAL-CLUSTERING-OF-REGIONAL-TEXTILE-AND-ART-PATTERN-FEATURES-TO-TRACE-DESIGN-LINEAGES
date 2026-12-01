# SIH26064 Project Report
## Hierarchical Clustering of Regional Textile and Art Pattern Features to Trace Design Lineages

### Abstract
This project is a browser-based cultural-heritage exploration tool built with HTML, CSS, JavaScript and a Python Flask backend. It extracts colour, geometric and texture descriptors from pattern images and applies agglomerative hierarchical clustering. The interface displays cluster assignments, a dendrogram, PCA feature-space projection and a downloadable feature table. The system identifies candidate visual similarities; it does not independently prove historical lineage.

### 1. Introduction
Regional textile and traditional art patterns preserve cultural knowledge through motifs, geometric arrangements, borders, colour palettes and textures. Comparing large digital collections manually is time-consuming. This project uses computer vision to organize patterns according to measurable visual features.

### 2. Problem Statement and Objectives
A repeatable method is needed to compare digitized patterns using colour, geometry and texture. Objectives are to upload images, preprocess them, extract features, apply multiple hierarchical linkage methods, visualize relationships and export data for expert review.

### 3. Proposed System
The frontend is built using HTML, CSS and JavaScript. Flask accepts uploads at `/api/analyze`, invokes image-processing modules, runs clustering, generates charts and returns JSON for browser rendering.

### 4. Requirements
Hardware: modern dual-core CPU, 8 GB RAM recommended and 500 MB free storage.
Software: Python 3.10+, Flask, OpenCV, Pillow, NumPy, Pandas, scikit-learn, SciPy, Matplotlib and a modern browser.

### 5. Modules
- `app.py`: Flask routes, file validation and analysis orchestration.
- `modules/preprocessing.py`: RGB conversion, resize and denoising.
- `modules/feature_extraction.py`: HSV histogram, dominant palette, edges, contours and texture.
- `modules/clustering.py`: standardization, hierarchical linkage and flat cluster labels.
- `modules/visualization.py`: dendrogram and PCA chart generation.
- `templates/index.html`: frontend structure.
- `static/style.css`: responsive styling.
- `static/app.js`: upload, API calls, result rendering and CSV export.

### 6. Methodology
Images are resized to 256×256 and lightly denoised. Colour features include a normalized 128-bin HSV histogram and up to five K-Means dominant colours. Geometry features include Canny edge density and contour statistics. Texture features include Laplacian variance, grayscale standard deviation and horizontal asymmetry. Features are standardized before clustering. Single, complete, average and Ward linkage are supported; Ward uses Euclidean distance. A dendrogram and PCA projection support exploratory interpretation.

### 7. Outputs
Image previews, cluster assignment cards, dendrogram, PCA scatter plot, feature table and CSV export.

### 8. Testing and Evaluation
Test image upload, invalid file handling, minimum image count, feature extraction, each linkage method, chart rendering and CSV download. Formal evaluation should compare linkage structures, assess robustness to crop and lighting changes, use silhouette score where appropriate and obtain expert review. No accuracy score is claimed by this prototype.

### 9. Limitations and Future Work
Hand-crafted features may not capture symbolic meaning. Results can change with crop, rotation, scale and lighting. Visual similarity does not prove origin or cultural ownership. Future work includes LBP/Gabor descriptors, deep embeddings, metadata, provenance records, cluster quality measures and expert annotation.

### 10. Conclusion
The prototype provides an interactive workflow for exploratory comparison of textile and art pattern images. It can help shortlist visual similarities for further research. Historical lineage claims require documentary evidence, provenance, geographic context and domain expertise.

### References
1. F. Pedregosa et al., “Scikit-learn: Machine Learning in Python,” Journal of Machine Learning Research, 12, 2825–2830, 2011.
2. OpenCV Documentation: https://docs.opencv.org/
3. SciPy Hierarchical Clustering: https://docs.scipy.org/doc/scipy/reference/cluster.hierarchy.html
4. Flask Documentation: https://flask.palletsprojects.com/

### Execution
`pip install -r requirements.txt` then `python app.py`; open `http://127.0.0.1:5000`.
