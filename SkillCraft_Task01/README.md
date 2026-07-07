# SkillCraft Technology - Data Science Internship

## Task 01: Data Visualization using Histogram and Bar Chart

### Objective
The objective of this task is to visualize the distribution of continuous and categorical variables using a histogram and a bar chart from the Titanic dataset.

---

## Dataset
- **Dataset:** Titanic Dataset
- **File Format:** CSV
- **Variables Used:**
  - Age (Continuous Variable)
  - Sex (Categorical Variable)

---

## Tools & Libraries
- Python
- Pandas
- Matplotlib
- Visual Studio Code (VS Code)
- Jupyter Notebook

---

## Steps Performed
- Imported the required libraries.
- Loaded the Titanic dataset.
- Explored the dataset using Pandas.
- Checked for missing values.
- Removed missing values from the **Age** column.
- Created a histogram for Age distribution.
- Created a bar chart for Gender distribution.
- Saved the visualizations.

---

## Visualizations

### 1. Age Distribution (Histogram)

**Observations**
- Most passengers were between **20 and 35 years** of age.
- The highest concentration of passengers falls in the **20–30 years** age group.
- Very few passengers were above **60 years** of age.
- The age distribution is slightly right-skewed.

### 2. Gender Distribution (Bar Chart)

**Observations**
- The dataset contains both **male** and **female** passengers.
- Male passengers significantly outnumber female passengers.
- The bar chart clearly compares the number of passengers in each gender category.

---

## Conclusion

The histogram provides insights into the age distribution of Titanic passengers, showing that most passengers were young adults. The bar chart illustrates the gender distribution, revealing that male passengers were more numerous than female passengers. Together, these visualizations help in understanding the demographic characteristics of the Titanic dataset and form an important part of Exploratory Data Analysis (EDA).

---

## Project Structure

```
SkillCraft_Task01/
│
├── data/
│   └── Titanic-Dataset.csv
│
├── notebooks/
│   └── Task01_EDA.ipynb
│
├── src/
│   └── visualization.py
│
├── images/
│   ├── age_histogram.png
│   └── gender_distribution.png
│
├── README.md
├── requirements.txt
└── .gitignore
```
## Output

### Age Distribution

![Age Distribution](images/age_histogram.png)

### Gender Distribution

![Gender Distribution](images/gender_distribution.png)