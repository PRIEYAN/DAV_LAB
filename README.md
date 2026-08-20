# CS4503 Data Analytics and Visualization Lab

16 separate programs prepared from the uploaded DAV Lab Manual, numbered 1–16 for easy GitHub submission.

## Structure
Each numbered folder contains a `program.py`. Shared datasets are under `data/`.

## Run
```bash
pip install -r requirements.txt
python 1/program.py
python 2/program.py
# ...
python 16/program.py
```

### Dataset note
The manual refers to UCI and Pima diabetes files that were not supplied as separate attachments. For a self-contained runnable repository, deterministic demo CSVs with the same column schema are included in `data/`. Replace them with the official datasets when available to reproduce the manual's exact numerical results. Program 4 uses a local CSV as the web-data example so it can run without internet access.
