# Smart Student Performance Predictor

A COMP-212L semester project that predicts student academic performance using rule-based reasoning and machine learning.

**Note:** The dataset in `data/students.csv` contains synthetic student data and is used for educational purposes.

## Features

- **Single Student Prediction:** Enter student marks and attendance to predict academic performance.
- **Whole Class Prediction:** Upload a CSV file to predict results for multiple students.
- **Data Cleaning:** Handles missing marks using class median values and identifies invalid records.
- **Performance Analysis:** Displays prediction summaries and attendance visualizations.
- **Model Comparison:** Compares rule-based predictions with a Decision Tree when actual results are provided.

## Installation and Setup

### VS Code (Windows)

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

### Anaconda

```bash
conda env create -f environment.yml
conda activate student-predictor
streamlit run app.py
```

### Google Colab

Upload `explore_colab.ipynb` to Google Colab and run all cells.

## User Guide

### 1. Single Student
- Enter the Student ID and Name.
- Enter attendance, quiz, assignment, and midterm marks.
- Click **Predict** to view the predicted performance and explanation.

### 2. Whole Class
- Upload a CSV file containing these columns:

`Student_ID, Name, Classes_Attended, Quiz, Assignment, Midterm`

- `Final_Result` is optional and is used for model comparison.
- Missing marks are filled using class median values.
- Invalid records are displayed separately and excluded from predictions.
- Download the prediction results as a CSV file.

## Sample Data

- `data/students.csv` – Synthetic student dataset.
- `data/wrong_inputs.csv` – Sample file for testing invalid inputs.

## Technologies Used

- Python
- Streamlit
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn

## Project Information

**Course:** COMP-212L  
**Project:** Smart Student Performance Predictor  
**Project Type:** Semester Project

**Disclaimer:** Predictions are educational estimates and should not be treated as definitive judgments of a student's academic ability.
