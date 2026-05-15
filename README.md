## 📊 Project Workflow

1. **Data Cleaning**
   - Handled missing values in Age and Fare
   - Removed or corrected inconsistent data

2. **Exploratory Data Analysis (EDA)**
   - Visualized data using Matplotlib and Seaborn
   - Analyzed survival patterns based on gender, class, and age

3. **Feature Engineering**
   - Created new features like Family Size (SibSp + Parch)
   - Extracted useful patterns from existing features

4. **Encoding**
   - Applied Label Encoding for binary features (Sex)
   - Applied One-Hot Encoding for categorical features (Embarked)

5. **Model Training**
   - Trained multiple machine learning models:
     - Logistic Regression
     - K-Nearest Neighbors (KNN)
     - Support Vector Machine (SVM)
     - Decision Tree

6. **Model Selection**
   - Compared models based on accuracy and cross-validation score
   - **Logistic Regression was selected as the final model**

7. **Why Logistic Regression?**
   - It gave stable and consistent performance
   - Less overfitting compared to complex models
   - Works well for binary classification problems like survival prediction
   - Faster and more interpretable than other models