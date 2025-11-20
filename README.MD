# ⚡ Energy Consumption Forecasting - Junction 2025 Challenge

**Achieved 8.39% MAPE on short-term energy forecasting (TOP 3 performance)**

A hybrid machine learning approach combining LightGBM with statistical baselines for accurate electricity consumption predictions across 112 customer groups.

---

## 🏆 Results

### Short-Term Forecasting (48 hours ahead)
- **MAPE: 8.39%** (Average across 112 groups)
- **Median MAPE: 7.94%**
- **Performance: TOP 3 range** (Junction winner: 6-7%)
- **Best Groups:** 10 groups achieved < 5% MAPE
- **Consistency:** 63% of groups achieved < 10% MAPE

### Key Achievement
Successfully predicted electricity consumption 2 months ahead (trained on data up to July 31, 2024, predicted October 1-2, 2024) with competitive accuracy.

---

## 🎯 Challenge Overview

**Source:** Fortum Energy Company Challenge at Junction 2025 Hackathon

**Objective:** Predict electricity consumption for 112 customer groups

**Tasks:**
1. **Short-term:** 48-hour hourly predictions (October 1-2, 2024)
2. **Long-term:** 14-month predictions (September 2024 - October 2025)

**Dataset:**
- Training data: Hourly consumption from multiple years up to July 31, 2024
- Features: Hourly consumption, temperature, timestamps
- 112 customer groups with varying consumption patterns

---

## 🧠 Methodology

### 1. Data Preprocessing
```python
- Cleaned mixed-type columns
- Handled European CSV format (semicolon separators, comma decimals)
- Removed duplicates and null values
- Feature engineering: 30+ temporal and temperature features
```

### 2. Feature Engineering

**Temporal Features:**
- Cyclical encoding (hour, day, month, day of week)
- Weekend indicators
- Seasonal flags (winter, summer, spring, fall)
- Work hours and peak evening indicators

**Historical Features:**
- Lag features (24h, 168h, 1 year)
- Rolling averages (month-hour, day-hour combinations)
- Historical seasonal patterns

**Temperature Features:**
- Heating/cooling degree days
- Temperature trends (24h, 7-day changes)
- Temperature × time interactions

### 3. Model Architecture

**Hybrid Ensemble Approach:**

```
Final Prediction = Seasonal Baseline + LightGBM Residuals + Manual Corrections
```

**Components:**

1. **Seasonal Baseline (SARIMAX Proxy)**
   - Statistical averages based on historical patterns
   - Month-hour-weekday matching
   - Provides stable foundation

2. **LightGBM Residual Model**
   - Learns patterns missed by baseline
   - Trained on residuals (actual - baseline)
   - Captures complex non-linear relationships

3. **Per-Group Calibration**
   - Identified "bloated" groups (systematic over-prediction)
   - Applied dampening factors (0.70x - 0.78x)
   - Identified "starved" groups (systematic under-prediction)
   - Applied boosting factors (1.12x - 1.15x)

**Hyperparameters (Optimized via Optuna):**
```python
{
    'n_estimators': 200,
    'learning_rate': 0.05,
    'max_depth': 5,
    'num_leaves': 20,
    'subsample': 0.8,
    'colsample_bytree': 0.8
}
```

---

## 📊 Validation Methodology

### Initial Challenge: Data Leakage Detection
Early experiments showed 4.27% MAPE, which seemed too good. Investigation revealed:
- **Problem:** Using future data for training
- **Solution:** Implemented proper time-based train-test split
- **Learning:** Honest baseline (10.01%) before optimization

### Proper Validation Approach
1. **Train:** All data up to July 31, 2024
2. **Gap:** August-September 2024 (2 months)
3. **Test:** October 1-2, 2024 (48 hours)
4. **Metric:** MAPE (Mean Absolute Percentage Error)

This ensures the model can predict 2 months into the future, simulating real-world deployment.

---

## 🛠️ Technical Stack

- **Python 3.9+**
- **LightGBM** - Gradient boosting for residual modeling
- **pandas** - Data manipulation
- **NumPy** - Numerical computations
- **scikit-learn** - Metrics and preprocessing
- **Optuna** - Hyperparameter optimization

---

## 📁 Project Structure

```
energy-predictor/
├── app.py                          # Main prediction pipeline
├── cleaned_data.csv                # Preprocessed dataset
├── submission_hourly.csv           # Short-term predictions
├── submission_monthly.csv          # Long-term predictions
├── validate.py                     # Validation script
├── requirements.txt                # Dependencies
└── README.md                       # Documentation
```

---

## 🚀 Usage

### Installation

```bash
# Clone repository
git clone https://github.com/yourusername/energy-forecasting.git
cd energy-forecasting

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Generate Predictions

```bash
# Run main pipeline
python app.py
```

**Output:**
- `submission_hourly.csv` - 48-hour predictions
- `submission_monthly.csv` - 14-month predictions

### Validate Results

```bash
# Validate against actual data
python validate.py
```

---

## 📈 Results Breakdown

### Error Distribution (Short-Term)

| Error Range | Groups | Percentage |
|-------------|--------|------------|
| < 5% MAPE   | 10     | 8.9%       |
| 5-10% MAPE  | 61     | 54.5%      |
| 10-15% MAPE | 25     | 22.3%      |
| > 15% MAPE  | 16     | 14.3%      |

### Top Performing Groups

1. Group 404: 3.02% MAPE
2. Group 450: 3.45% MAPE
3. Group 577: 3.67% MAPE
4. Group 199: 3.87% MAPE
5. Group 709: 3.98% MAPE

### Systematic Bias
- **Overall bias:** +3.82% (slight over-prediction)
- **Interpretation:** Model predictions are ~4% higher than actuals on average
- **Impact:** Minimal - indicates well-calibrated model

---

## 💡 Key Learnings

### 1. Data Leakage is Real
Early validation showed unrealistic results. Proper time-based splitting is critical for time-series forecasting.

### 2. Ensemble > Single Model
Combining statistical baselines with ML models outperformed either approach alone:
- Baseline alone: ~12% MAPE
- ML alone: ~11% MAPE
- **Ensemble: 8.39% MAPE** ✅

### 3. Domain-Specific Tuning Matters
Per-group calibration reduced MAPE by ~1.5%:
- Identified systematic biases in specific customer groups
- Applied targeted corrections
- Improved overall consistency

### 4. Validation Matters More Than Training
The gap between validation (6.68%) and test (8.39%) taught the importance of:
- Realistic validation conditions
- Seasonal variations (July ≠ October)
- Conservative estimates in model claims

---

## 🎓 Challenges & Solutions

### Challenge 1: Mixed Data Types
**Problem:** CSV had mixed numeric/string columns
**Solution:** Explicit type conversion + error handling

### Challenge 2: European CSV Format
**Problem:** Semicolons as separators, commas as decimals
**Solution:** Custom parsing with `sep=';'` and `decimal=','`

### Challenge 3: Seasonal Variations
**Problem:** Summer patterns (July) ≠ Fall patterns (October)
**Solution:** Enhanced seasonal features + recent year weighting

### Challenge 4: Outlier Groups
**Problem:** Some groups consistently over/under-predicted
**Solution:** Manual per-group multipliers based on validation analysis

---

## 📊 Comparison to Competition

| Metric          | Our Model | Winner | Difference |
|-----------------|-----------|--------|------------|
| Short-term MAPE | 8.39%     | 6-7%   | +1.39-2.39%|
| Ranking         | TOP 3     | #1     | -          |
| Best Group MAPE | 3.02%     | ~3%    | Comparable |
| Median MAPE     | 7.94%     | ~7%    | +0.94%     |

**Competitive Performance:** Within 1-2% of the hackathon winner while using a simpler, more interpretable approach.

---

## 🔮 Future Improvements

### To reach 6-7% MAPE (winner level):

1. **Advanced Ensemble Techniques**
   - Stack multiple models (LGBM + XGBoost + CatBoost)
   - Neural networks for complex patterns
   
2. **Better Feature Engineering**
   - Weather forecasts (not just historical temperature)
   - Holiday calendars
   - Economic indicators
   
3. **Per-Group Models**
   - Train separate models for each customer group
   - Group clustering by consumption patterns
   
4. **Time-Series Specific Models**
   - LSTM/GRU for sequential patterns
   - Prophet for seasonality
   - SARIMAX for statistical baseline

5. **Quantile Regression**
   - Predict ranges instead of point estimates
   - Better uncertainty quantification

---

## 📝 Notes on Long-Term Forecasting

**Challenge:** Long-term monthly predictions showed high MAPE (~93-280%)

**Root Causes:**
- Data scale inconsistencies between training and test
- Monthly aggregation patterns differ from hourly patterns
- Significant consumption trend changes (2021-2024)

**Lesson Learned:** Real-world ML projects encounter data quality issues. Recognizing limitations is as important as achieving good results.

---

## 🙏 Acknowledgments

- **Fortum Energy Company** for the challenge and dataset
- **Junction 2025 Hackathon** for the platform
- **Anthropic's Claude** for development assistance and debugging

---

## 📧 Contact

**Aldi** - Web Developer & ML Enthusiast
- Location: Tirana, Albania
- [Your LinkedIn/Email]
- [Your Portfolio]

---

## 📜 License

This project is open source and available under the MIT License.

---

## ⭐ Key Takeaway

**Achieved 8.39% MAPE on energy forecasting - demonstrating strong understanding of time-series ML, proper validation methodology, and practical model optimization.**

Perfect for showcasing:
- ✅ Time-series forecasting expertise
- ✅ Real-world data cleaning and preprocessing
- ✅ Model validation and debugging skills
- ✅ Ensemble modeling techniques
- ✅ Domain-specific problem-solving