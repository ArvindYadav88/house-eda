import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="House EDA", layout="wide")
st.title("🏠 House Price EDA Dashboard")


@st.cache_data
def load_data():
    df = pd.read_csv('EDA_House.csv')
    df = df.loc[:, ~df.columns.str.contains('^Unnamed')]
    return df


df = load_data()
clean_data = df.dropna()

st.sidebar.header("Filters")

if 'Total_Floor' in clean_data.columns:
    min_floor = int(clean_data['Total_Floor'].min())
    max_floor = int(clean_data['Total_Floor'].max())
    floor_range = st.sidebar.slider(
        "Total Floor", min_floor, max_floor, (min_floor, max_floor))
    clean_data = clean_data[(clean_data['Total_Floor'] >= floor_range[0]) &
                            (clean_data['Total_Floor'] <= floor_range[1])]

st.subheader("Dataset Overview")
col1, col2, col3 = st.columns(3)
col1.metric("Total Rows", len(clean_data))
col2.metric("Avg Price", f"{clean_data['Price'].mean():.2f} L")
if 'Current_Floor' in clean_data.columns:
    col3.metric("Avg Floor", f"{clean_data['Current_Floor'].mean():.1f}")

st.dataframe(clean_data.head())

tab1, tab2, tab3, tab4 = st.tabs(
    ["Scatter Plots", "Histograms", "Correlation", "Location Compare"])

with tab1:
    st.subheader("Scatter Plot Analysis")
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    axes[0].scatter(clean_data['Total_Floor'],
                    clean_data['Current_Floor'], color='red', alpha=0.6)
    axes[0].set_xlabel('Total Floors')
    axes[0].set_ylabel('Current Floor')
    axes[0].set_title('Current vs Total Floors')

    axes[1].scatter(clean_data['Current_Floor'],
                    clean_data['Price'], color='orange', alpha=0.6)
    axes[1].set_xlabel('Current Floor')
    axes[1].set_ylabel('Price in Lakhs')
    axes[1].set_title('Price vs Current Floor')
    plt.tight_layout()
    st.pyplot(fig)

with tab2:
    st.subheader("Distribution Analysis")
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    axes[0].hist(clean_data['Current_Floor'].dropna(), bins=15,
                 color='red', edgecolor='black', alpha=0.7)
    axes[0].set_xlabel('Current Floor')
    axes[0].set_ylabel('Frequency')
    axes[0].set_title('Current Floor Distribution')

    axes[1].hist(clean_data['Price'].dropna(), bins=15,
                 color='orange', edgecolor='black', alpha=0.7)
    axes[1].set_xlabel('Price in Lakhs')
    axes[1].set_ylabel('Frequency')
    axes[1].set_title('Price Distribution')
    plt.tight_layout()
    st.pyplot(fig)

with tab3:
    st.subheader("Correlation Heatmap")
    numeric_cols = clean_data.select_dtypes(
        include=['int64', 'float64']).columns
    fig, ax = plt.subplots(figsize=(10, 8))
    sns.heatmap(clean_data[numeric_cols].corr(),
                annot=True, cmap='coolwarm', ax=ax)
    st.pyplot(fig)

with tab4:
    st.subheader("Location Comparison")
    if 'location' in clean_data.columns and 'Price' in clean_data.columns:
        col1, col2 = st.columns(2)
        locations = sorted(clean_data['location'].dropna().unique())

        with col1:
            loc1 = st.selectbox("First Location", locations, index=0)
        with col2:
            loc2 = st.selectbox("Second Location", locations,
                                index=1 if len(locations) > 1 else 0)

        if loc1 != loc2:
            data1 = clean_data[clean_data['location'] == loc1]
            data2 = clean_data[clean_data['location'] == loc2]

            avg_price1 = data1['Price'].mean()
            avg_price2 = data2['Price'].mean()
            count1 = len(data1)
            count2 = len(data2)

            st.write("### Comparison Result")
            c1, c2, c3 = st.columns(3)
            c1.metric(f"{loc1} - Avg Price", f"{avg_price1:.2f} L",
                      f"{avg_price1 - avg_price2:.2f} L")
            c2.metric(f"{loc2} - Avg Price", f"{avg_price2:.2f} L",
                      f"{avg_price2 - avg_price1:.2f} L")
            c3.metric("Total Properties", f"{count1} vs {count2}")

            st.write("---")
            if avg_price1 < avg_price2:
                st.success(
                    f"**{loc1} is better** - Avg price ₹{avg_price2 - avg_price1:.2f} L is low")
            elif avg_price2 < avg_price1:
                st.success(
                    f"**{loc2} is better** - Avg price ₹{avg_price1 - avg_price2:.2f} L is low")
            else:
                st.info("First and Second location Price are same")

            fig, ax = plt.subplots(figsize=(8, 5))
            locations_data = pd.DataFrame({
                'Location': [loc1, loc2],
                'Avg Price': [avg_price1, avg_price2]
            })
            ax.bar(locations_data['Location'], locations_data['Avg Price'], color=[
                   'green', 'red'])
            ax.set_ylabel('Avg Price in Lakhs')
            ax.set_title('Price Comparison')
            st.pyplot(fig)

            if 'CarpetArea' in clean_data.columns:
                price_per_sqft1 = (
                    data1['Price'] * 100000 / data1['CarpetArea']).mean()
                price_per_sqft2 = (
                    data2['Price'] * 100000 / data2['CarpetArea']).mean()

                st.write("---")
                st.write("**Price per Sq.Ft Analysis:**")
                col_a, col_b = st.columns(2)
                col_a.metric(f"{loc1}", f"₹{price_per_sqft1:.0f}/sqft")
                col_b.metric(f"{loc2}", f"₹{price_per_sqft2:.0f}/sqft")

                if price_per_sqft1 < price_per_sqft2:
                    st.info(
                        f"📍 {loc1} per sqft rate ₹{price_per_sqft2 - price_per_sqft1:.0f} is low")
                else:
                    st.info(
                        f"📍 {loc2} per sqft rate ₹{price_per_sqft1 - price_per_sqft2:.0f} is low")

                with st.expander("See Detailed Stats"):
                    st.write(f"**{loc1}**")
                    st.write(data1['Price'].describe())
                    st.write(f"**{loc2}**")
                    st.write(data2['Price'].describe())
        else:
            st.warning("Select location different and different")
    else:
        st.error("Data have No 'location' or not 'Price' column")
