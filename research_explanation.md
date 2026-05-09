# STOCK MARKET TREND PREDICTION USING MACHINE LEARNING

## ABSTRACT
Stock market trend prediction plays a vital role in investment decision-making by helping investors understand market behavior and forecast future price movements. With the rapid growth of financial data, automated and intelligent analysis systems are essential for extracting meaningful insights. This project presents a **Stock Market Trend Prediction System** using Python and the Django web framework to analyze historical stock datasets and identify market trends using supervised machine learning models.

The system utilizes Python-based data analysis and machine learning libraries (Pandas, Scikit-Learn) to process and analyze pre-collected CSV datasets containing stock price data, including Opening price, Closing price, High, Low, and Trading Volume. Data preprocessing techniques such as data cleaning, handling missing values, normalization, and feature extraction are applied to improve the accuracy of the prediction models. Technical indicators like Moving Averages (MA), Relative Strength Index (RSI), and MACD are engineered as features to evaluate stock performance. 

This research-oriented project focuses on comparing the prediction accuracy of various machine learning algorithms, primarily focusing on Random Forest Classifiers and Support Vector Machines (SVM). Django is employed to develop a user-friendly web application that allows users to upload datasets, trigger the training pipeline, and visualize prediction results through interactive charts and performance metrics. Experimental results demonstrate the effectiveness of supervised learning models in identifying upward, downward, and stable market trends. The proposed offline web-based solution provides an accessible platform for demonstrating predictive modeling, making it an ideal academic exploration of financial data analytics.

**Keywords:** Stock Market Prediction, Python, Django Framework, Machine Learning, Supervised Learning, Technical Indicators, Data Visualization, CSV Dataset Analysis.

---

## 1. Problem Statement
The stock market is highly volatile and influenced by numerous factors, making manual prediction difficult and error-prone. Traditional investment strategies often struggle to process the vast amounts of historical data required to identify subtle recurring patterns. There is a need for an automated system capable of ingesting raw historical stock datasets, preprocessing the data, training predictive models, and clearly visualizing the expected trends and model accuracy, aiding in a structured academic analysis of machine learning efficacy in financial contexts.

---

## 2. Methodology & System Architecture

This project is structured as an offline, dataset-driven machine learning pipeline. It moves away from real-time API polling to focus on the core steps of a data science lifecycle: Data Acquisition (Upload), Preprocessing, Model Training, Prediction, and Evaluation.

### System Architecture Flow:
1.  **User Input:** The user uploads a historical stock dataset (CSV format) via the Django web interface.
2.  **Data Processing:** The backend reads the CSV using Pandas, handles missing values, and engineers technical features (RSI, Moving Averages).
3.  **Model Training pipeline:** The cleaned data is split into training and testing sets. A supervised Machine Learning model (e.g., Random Forest) is trained on the historical patterns.
4.  **Prediction Generation:** The trained model evaluates the test set and generates trend predictions (Up/Down).
5.  **Evaluation & Visualization:** The system calculates accuracy metrics (Accuracy, Precision, Recall) and renders interactive visualizations (Chart.js) comparing actual trends versus predicted trends on the web dashboard.

---

## 3. Module Descriptions

The system is modularized into five distinct components to ensure a clean separation of concerns and a structured research workflow:

### Module 1: Dataset Upload Module
-   **Functionality:** Provides a secure web interface for users to upload historical stock data files (typically CSV).
-   **Core Technologies:** Django Forms, HTML/Bootstrap.
-   **Output:** Stores the uploaded dataset securely on the server for processing.

### Module 2: Data Preprocessing Module
-   **Functionality:** Cleans and prepares the raw uploaded data. This includes dropping null values, normalizing price columns, and generating new predictive features (Technical Indicators like 20-day MA, 50-day MA, and RSI).
-   **Core Technologies:** Python, Pandas, NumPy.
-   **Output:** A clean, structurally sound Dataframe ready for machine learning consumption.

### Module 3: Model Training Module
-   **Functionality:** Splits the preprocessed dataset into training (e.g., 80%) and testing (20%) subsets. It then initializes and trains supervised learning algorithms (e.g., Random Forest Classifier) to learn the mapping between historical features and future price directions.
-   **Core Technologies:** Scikit-Learn.
-   **Output:** A trained machine learning model object (and optionally saved weights/pickle files).

### Module 4: Prediction Module
-   **Functionality:** Applies the trained model to the testing dataset to generate discrete trend predictions (e.g., 1 for Uptrend, 0 for Downtrend).
-   **Core Technologies:** Scikit-Learn Model Inference, Python.
-   **Output:** An array of predicted values corresponding to the test dates.

### Module 5: Result Visualization Module
-   **Functionality:** Compares the predictions against the actual outcomes to compute performance metrics (Accuracy Score, Confusion Matrix). It then dynamically renders these metrics and historical price charts on the results page.
-   **Core Technologies:** Django Templates, Chart.js, HTML5/CSS3.
-   **Output:** An interactive graphical dashboard displaying model effectiveness and stock trend graphs.

---

## 4. Expected Outcome and Conclusion
The successful implementation of this project will result in a comprehensive, offline machine learning demonstration platform. It will allow academic evaluation of how well historical numerical data and technical indicators can be utilized by supervised learning models, thereby demonstrating proficiency in data science, backend web development (Django), and result interpretability.
