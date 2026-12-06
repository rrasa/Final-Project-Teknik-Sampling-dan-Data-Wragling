# Spotify Songs: Data Wrangling and Exploratory Data Analysis

**Final Project: Teknik Sampling dan Data Wrangling**

## 1. Project Overview

This project focuses on data quality assessment, data cleaning, transformation, validation, and exploratory data analysis (EDA) using the Spotify Songs dataset.

The primary objective is to transform raw Spotify song data into a structured and analysis-ready dataset through a reproducible data wrangling workflow. The project also explores music genre distributions, track popularity, and audio feature characteristics.

This project emphasizes data preparation and descriptive analysis. Predictive machine learning models are outside its scope.

## 2. Project Objectives

1. Understand the structure and characteristics of the raw Spotify dataset.
2. Identify data quality issues, including missing values, duplicate observations, inconsistent formats, and invalid records.
3. Apply appropriate data cleaning and transformation techniques.
4. Validate the processed dataset using predefined quality checks.
5. Conduct exploratory data analysis to answer the analytical questions.
6. Document the workflow to support reproducibility and transparency.

## 3. Dataset Description

The project uses the Spotify Songs / Spotify Genre Dataset.

The dataset contains song metadata, playlist information, popularity scores, and audio features.

Examples of variables include:

- `track_id`: Unique identifier of a track.
- `track_name`: Song title.
- `track_artist`: Artist name.
- `track_popularity`: Popularity score.
- `playlist_genre`: Playlist genre.
- `playlist_subgenre`: Playlist subgenre.
- `danceability`: Danceability score.
- `energy`: Energy score.
- `valence`: Musical positiveness score.
- `tempo`: Estimated tempo in beats per minute.

**Original dataset source:**  
[Insert the verified original dataset URL here.]

If redistribution of the original dataset is not permitted, users should access it through the original source rather than downloading it from this repository.

## 4. Repository Structure

```text
Final-Project-Teknik-Sampling-dan-Data-Wragling/
├── data/
│   ├── raw/
│   ├── interim/
│   └── processed/
├── notebooks/
│   ├── 01_data_understanding.ipynb
│   ├── 02_quality_assessment.ipynb
│   ├── 03_cleaning_transformation.ipynb
│   └── 04_Validation_EDA.ipynb
├── src/
│   ├── __init__.py
│   ├── cleaning.py
│   ├── transformation.py
│   └── validation.py
├── reports/
│   ├── data_dictionary.csv
│   ├── quality_issue_log.csv
│   ├── quality_before_after.csv
│   ├── validation_results.csv
│   └── final_report.md
├── figures/
├── requirements.txt
├── README.md
└── .gitignore
```

## 5. Methodology

The project follows a sequential data wrangling workflow:

### Stage 1: Data Understanding

Inspect the dataset structure, variable types, dimensions, descriptive statistics, and initial data characteristics.

### Stage 2: Data Quality Assessment

Identify missing values, duplicate records, inconsistent data formats, invalid values, and potential anomalies.

### Stage 3: Data Cleaning and Transformation

Apply documented cleaning decisions, including metadata completeness handling, audio extraction failure handling, text standardization, duplicate resolution, flag creation, and data type conversion.

Only transformations implemented in the project notebooks and Python scripts are considered completed.

### Stage 4: Data Validation

Evaluate the processed dataset using schema checks, completeness checks, domain constraints, uniqueness checks, and reproducibility tests.

### Stage 5: Exploratory Data Analysis

Conduct descriptive analysis using statistical summaries, visualizations, and evidence-based findings.

## 6. Key Findings

The final findings will be reported after the EDA notebook has been executed successfully.

1. **Genre distribution:** [Insert finding supported by the processed dataset.]
2. **Track popularity:** [Insert finding supported by the processed dataset.]
3. **Audio feature relationships:** [Insert finding supported by the processed dataset.]

See the EDA notebook and reports directory for detailed results.

## 7. Reproducibility Instructions

### Requirements

- Python 3.10 or later
- Jupyter Notebook or VS Code
- Git

### Installation

Clone this repository:

```bash
git clone https://github.com/rrasa/Final-Project-Teknik-Sampling-dan-Data-Wragling.git
cd Final-Project-Teknik-Sampling-dan-Data-Wragling
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the notebooks in the following order:

1. `01_data_understanding.ipynb`
2. `02_quality_assessment.ipynb`
3. `03_cleaning_transformation.ipynb`
4. `04_Validation_EDA.ipynb`

Ensure the original dataset is available at the location specified in the notebook configuration.

## 8. Team Members and Contributions

| Member | Student ID | Contributions |
|---|---|---|
| Muhammad Rasya Samrid Pratama | 5052251033 | [Specify actual contributions] |
| Stevanus Fisichella Widyanto | 5052251006 | [Specify actual contributions] |

Contributions should be updated according to the actual division of work.

## 9. Kaggle Publication

**Public Kaggle Notebook:** [Insert published Kaggle Notebook URL here.]

The Kaggle Notebook presents the dataset description, data quality assessment, cleaning and transformation workflow, validation, exploratory analysis, findings, and limitations.

## 10. Limitations

- The dataset may not represent all Spotify tracks or listeners.
- Popularity scores may vary over time.
- A track may appear in multiple playlists, so observations do not necessarily represent unique songs.
- Removing incomplete or invalid observations may affect the composition of the analyzed sample.
- Correlation between audio features does not establish causality.

## 11. License and Data Usage

The original dataset remains subject to its source license and redistribution terms. Users should verify the applicable terms before reusing or redistributing the data.

---

**Project:** Final Project - Teknik Sampling dan Data Wrangling  
**Repository:** [GitHub Repository](https://github.com/rrasa/Final-Project-Teknik-Sampling-dan-Data-Wragling)
