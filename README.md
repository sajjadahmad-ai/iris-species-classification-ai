# iris-species-classification-ai
Iris flower species classification using Machine Learning and Streamlit.


# 🌸 Iris Species Classification Using AI

A Machine Learning project that predicts the species of an Iris flower based on its sepal and petal measurements.

## 📌 Project Overview

This project uses Machine Learning to classify Iris flowers into one of three species:

* Iris Setosa
* Iris Versicolor
* Iris Virginica

The trained model is saved using Joblib and integrated into a Streamlit web application for interactive predictions.

## 📂 Project Structure

```text
iris-species-classification-ai/
│
├── Iris.csv                 # Dataset
├── Model_Training.ipynb     # Model training and evaluation
├── model.joblib             # Trained Machine Learning model
├── app.py                   # Streamlit web application
└── README.md                # Project documentation
```

## 🛠️ Technologies Used

* Python
* Pandas
* Scikit-learn
* Joblib
* Streamlit
* Jupyter Notebook

## 📊 Dataset

The project uses the Iris dataset containing flower measurements such as:

* Sepal Length
* Sepal Width
* Petal Length
* Petal Width

These features are used to predict the flower species.

## 🤖 Machine Learning Workflow

1. Load the Iris dataset.
2. Perform data preprocessing.
3. Select features and target variable.
4. Split the dataset into training and testing sets.
5. Train a Machine Learning classification model.
6. Evaluate the model.
7. Save the trained model using Joblib.
8. Build a Streamlit web application.
9. Use the trained model to make predictions.

## 🚀 Run the Project Locally

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/iris-species-classification-ai.git
```

### 2. Navigate to the project directory

```bash
cd iris-species-classification-ai
```

### 3. Install the required libraries

```bash
pip install pandas scikit-learn joblib streamlit
```

### 4. Run the Streamlit application

```bash
streamlit run app.py
```

The application will open in your web browser.

## 🎯 Features

* Interactive flower measurement inputs
* Machine Learning based prediction
* Iris species classification
* Simple and user-friendly Streamlit interface
* Pre-trained model loaded using Joblib

## 📈 Prediction

The application takes four measurements as input:

```text
Sepal Length
Sepal Width
Petal Length
Petal Width
```

Live Demo : https://iris-species-classification-ai-chny7smrk3yqgdgaf2jgx6.streamlit.app

It then predicts the corresponding Iris flower species.

## 👨‍💻 Author

**Sajjad Ahmad**

Interested in Artificial Intelligence, Machine Learning, and Deep Learning.
