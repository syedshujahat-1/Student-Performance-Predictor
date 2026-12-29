# Smart Student Performance Predictor
COMP-212L semester project. Data in `data/students.csv` is synthetic.

## Run (VS Code, Windows)
    python -m venv .venv
    .venv\Scripts\activate
    pip install -r requirements.txt
    streamlit run app.py

Anaconda instead: `conda env create -f environment.yml`, then `conda activate student-predictor`.
Google Colab: upload `explore_colab.ipynb` and run all cells.

## User guide
- Single Student: enter marks, press Predict.
- Whole Class: upload a CSV with Student_ID, Name, Classes_Attended (/32), Quiz (/20), Assignment (/20), Midterm (/30). Final_Result is optional.
- Missing marks are filled with the class median and noted. Invalid rows are listed and not predicted.
- Test with `data/wrong_inputs.csv`.
