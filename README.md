# Barbell Exercise Recognition and Repetition Counting

## Overview

This project uses accelerometer and gyroscope sensor data collected during barbell workouts to:

* Classify exercises automatically
* Count exercise repetitions
* Analyze movement patterns using signal processing techniques
* Compare multiple machine learning models

The system processes raw IMU sensor data, extracts meaningful features, trains classification models, and estimates the number of repetitions performed during each exercise.

---

## Exercises Supported

* Bench Press
* Squat
* Deadlift
* Overhead Press (OHP)
* Barbell Row
* Rest

---

## Project Pipeline

### 1. Data Processing

* Load raw sensor data
* Handle missing values
* Clean sensor measurements
* Calculate exercise duration

### 2. Exploratory Data Analysis

* Visualize accelerometer signals
* Visualize gyroscope signals
* Analyze exercise patterns

### 3. Outlier Detection

Implemented:

* Chauvenet's Criterion
* Local Outlier Factor (LOF)

Outliers are removed before feature engineering.

### 4. Signal Processing

Applied:

* Butterworth Low-Pass Filter

Purpose:

* Remove sensor noise
* Smooth accelerometer and gyroscope signals

### 5. Feature Engineering

#### Principal Component Analysis (PCA)

* Dimensionality reduction
* Capture dominant motion patterns

#### Temporal Features

Generated:

* Rolling Mean
* Rolling Standard Deviation

#### Frequency Features

Generated using Fourier Transform:

* Dominant Frequency
* Frequency Power Spectrum
* Frequency Weighted Metrics

#### Magnitude Features

Created:

* Accelerometer Magnitude (acc_r)
* Gyroscope Magnitude (gyr_r)

### 6. Clustering

Implemented:

* K-Means Clustering

Purpose:

* Discover hidden movement patterns
* Create additional cluster-based features

### 7. Feature Selection

Forward Feature Selection was used to identify the most informative features.

Selected Features:

* acc_z_freq_0.0_Hz_ws_14
* acc_x_freq_0.0_Hz_ws_14
* duration
* acc_y_max_freq
* gyr_r_freq_0.0_Hz_ws_14
* acc_r_freq_2.5_Hz_ws_14
* pca_1
* gyr_z_max_freq
* acc_r_freq_1.071_Hz_ws_14
* gyr_r_freq_1.786_Hz_ws_14

---

## Machine Learning Models

The following models were evaluated:

* Random Forest
* Decision Tree
* K-Nearest Neighbors (KNN)
* Naive Bayes
* Feed Forward Neural Network

Hyperparameter tuning was performed using GridSearchCV.

### Evaluation Metrics

* Accuracy
* Confusion Matrix
* Participant-Based Validation

---

## Repetition Counting

A repetition counting system was implemented using:

* Low-Pass Filtering
* Peak Detection
* Local Maxima Identification

The model estimates the number of repetitions performed for each exercise set.

### Evaluation

Metric used:

* Mean Absolute Error (MAE)

---

## Technologies Used

### Programming Language

* Python

### Libraries

* NumPy
* Pandas
* Matplotlib
* Seaborn
* SciPy
* Scikit-Learn
* Joblib

---

## Project Structure

```text
data/
├── raw/
├── interim/
├── processed/

src/
├── data/
├── features/
├── models/
├── visualization/

reports/
├── figures/
```

## Installation

Clone the repository:

```bash
git clone <repository-url>
cd <repository-name>
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Run the Project

### Outlier Detection

```bash
python src/features/remove_outliers.py
```

### Feature Engineering

```bash
python src/features/build_features.py
```

### Model Training and Evaluation

```bash
python src/models/train_model.py
```

### Repetition Counting

```bash
python src/features/count_repetitions.py
```

---

## Results

The project successfully:

* Classifies barbell exercises using wearable sensor data
* Extracts meaningful temporal and frequency-domain features
* Identifies the most important predictive features
* Evaluates multiple machine learning models
* Counts exercise repetitions automatically

---

## Future Improvements

* Real-time exercise recognition
* Deep Learning models (LSTM / Transformers)
* Mobile application integration
* Live workout tracking
* Personalized fitness analytics

---


