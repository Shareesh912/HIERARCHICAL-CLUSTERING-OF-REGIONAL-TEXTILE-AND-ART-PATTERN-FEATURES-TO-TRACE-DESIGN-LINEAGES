from flask import Flask, render_template, request, jsonify, send_file
from pathlib import Path
from io import BytesIO
import pandas as pd, base64
from PIL import Image
from modules.preprocessing import preprocess_image
from modules.feature_extraction import extract_features
from modules.clustering import run_hierarchical
from modules.visualization import make_dendrogram, make_pca_plot

app=Flask(__name__)
app.config["MAX_CONTENT_LENGTH"]=30*1024*1024
ALLOWED={"png","jpg","jpeg","webp"}

def valid(name):
    return "." in name and name.rsplit(".",1)[1].lower() in ALLOWED

def data_url(image):
    b=BytesIO(); image.save(b,format="PNG")
    return "data:image/png;base64,"+base64.b64encode(b.getvalue()).decode()

@app.route("/")
def home(): return render_template("index.html")

@app.route("/api/sample-images")
def sample_images():
    folder=Path(__file__).parent/"dataset"/"sample_patterns"
    return jsonify({"images":sorted(p.name for p in folder.glob("*.png"))})

@app.route("/api/sample/<path:filename>")
def sample_file(filename):
    return send_file(Path(__file__).parent/"dataset"/"sample_patterns"/filename,mimetype="image/png")

@app.route("/api/analyze",methods=["POST"])
def analyze():
    uploads=request.files.getlist("images")
    if len(uploads)<2: return jsonify({"error":"Please provide at least two images."}),400
    method=request.form.get("linkage","ward").lower()
    metric=request.form.get("metric","euclidean").lower()
    try: k=int(request.form.get("clusters",3))
    except ValueError: return jsonify({"error":"Cluster count must be a number."}),400
    if method not in {"single","complete","average","ward"}: return jsonify({"error":"Invalid linkage."}),400
    if metric not in {"euclidean","cosine","manhattan"}: return jsonify({"error":"Invalid distance metric."}),400
    records=[]; vectors=[]; names=[]; previews=[]; palettes=[]
    for f in uploads:
        if not f.filename or not valid(f.filename): continue
        try:
            original=Image.open(f.stream).convert("RGB")
            processed=preprocess_image(original)
            features,palette=extract_features(processed)
            names.append(Path(f.filename).stem); records.append({"Pattern":names[-1],**features})
            vectors.append(list(features.values())); previews.append(data_url(original)); palettes.append(palette)
        except Exception as e: return jsonify({"error":f"Could not process {f.filename}: {e}"}),400
    if len(vectors)<2: return jsonify({"error":"At least two valid images are required."}),400
    try:
        result=run_hierarchical(vectors,method,metric,k)
        df=pd.DataFrame(records); df["Cluster"]=[int(x) for x in result["labels"]]
        groups={}
        for i,label in enumerate(result["labels"]):
            groups.setdefault(str(int(label)+1),[]).append({"name":names[i],"preview":previews[i],"palette":[list(c) for c in palettes[i]]})
        return jsonify({"features":df.round(5).to_dict("records"),"feature_columns":list(df.columns),
          "clusters":groups,"dendrogram":make_dendrogram(result["linkage_matrix"],names),
          "pca_plot":make_pca_plot(vectors,result["labels"],names),"linkage":method,
          "metric":result["effective_metric"],"count":len(names)})
    except Exception as e: return jsonify({"error":f"Analysis failed: {e}"}),500

if __name__=="__main__": app.run(host="127.0.0.1",port=5000,debug=True)
