---
title: House EDA
emoji: 🏠
colorFrom: blue
colorTo: green
sdk: streamlit
sdk_version: 1.58.0
app_file: app.py
pinned: false
---

# 🏠 House Price EDA Dashboard

Streamlit app to explore House dataset with filters, scatter plots, histograms, correlation heatmap, and location comparison.

## 🚀 Live App Link
**Try it here: [https://arvindY88-house-eda.hf.space](https://huggingface.co/spaces/arvindY88/house-eda)

## 📊 Features
1.  **Filters**: Total Floor ke hisaab se data filter karo
2.  **Scatter Plots**: Floor vs Price analysis 
3.  **Histograms**: Current Floor aur Price ka distribution
4.  **Correlation**: Saare numeric columns ka heatmap
5.  **Location Compare**: 2 location ka Avg Price + Price per Sq.Ft compare

## 📁 Dataset
`EDA_House.csv` - House data with Price, Floor, Location, CarpetArea etc.

## 🛠️ Run Locally
```bash
pip install -r requirements.txt
streamlit run app.py
