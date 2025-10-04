"""
Streamlit Dashboard for Urban Infrastructure Strain Prediction

This dashboard provides an interactive interface for exploring urban strain predictions
and visualizing the analysis results.
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import sys
import os

# Add src directory to path
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from data_collection.api_collector import UrbanDataCollector
from models.strain_predictor import UrbanStrainPredictor

st.set_page_config(
    page_title="Urban Infrastructure Strain Predictor",
    page_icon="🏙️",
    layout="wide",
    initial_sidebar_state="expanded"
)

@st.cache_data
def load_sample_data():
    """Load sample data for demonstration"""
    np.random.seed(42)
    n_cities = 200
    
    cities = [
        "Tokyo", "Delhi", "Shanghai", "São Paulo", "Mexico City", "Cairo", "Mumbai", 
        "Beijing", "Dhaka", "Osaka", "New York", "Karachi", "Buenos Aires", "Chongqing",
        "Istanbul", "Kolkata", "Manila", "Lagos", "Rio de Janeiro", "Tianjin", "Kinshasa",
        "Guangzhou", "Los Angeles", "Moscow", "Shenzhen", "Lahore", "Bangalore", "Paris",
        "Bogotá", "Jakarta", "Chennai", "Lima", "Bangkok", "Seoul", "Hyderabad", "London",
        "Tehran", "Chicago", "Chengdu", "Nanjing", "Wuhan", "Ho Chi Minh City", "Luanda",
        "Ahmedabad", "Kuala Lumpur", "Xi'an", "Hong Kong", "Dongguan", "Hangzhou", "Foshan"
    ] * 4  # Repeat to get 200 cities
    
    countries = [
        "Japan", "India", "China", "Brazil", "Mexico", "Egypt", "India", "China", "Bangladesh",
        "Japan", "USA", "Pakistan", "Argentina", "China", "Turkey", "India", "Philippines",
        "Nigeria", "Brazil", "China", "Congo", "China", "USA", "Russia", "China", "Pakistan",
        "India", "France", "Colombia", "Indonesia", "India", "Peru", "Thailand", "South Korea",
        "India", "UK", "Iran", "USA", "China", "China", "China", "Vietnam", "Angola", "India",
        "Malaysia", "China", "Hong Kong", "China", "China", "China"
    ] * 4
    
    data = pd.DataFrame({
        'city': cities[:n_cities],
        'country': countries[:n_cities],
        'urban_population': np.random.uniform(500000, 15000000, n_cities),
        'urban_growth_rate': np.random.uniform(-1, 10, n_cities),
        'gdp_per_capita': np.random.uniform(1000, 80000, n_cities),
        'population_density': np.random.uniform(100, 15000, n_cities),
        'access_to_water_pct': np.random.uniform(30, 100, n_cities),
        'co2_per_capita': np.random.uniform(0.5, 25, n_cities),
        'infrastructure_score': np.random.uniform(20, 95, n_cities),
        'latitude': np.random.uniform(-60, 70, n_cities),
        'longitude': np.random.uniform(-180, 180, n_cities)
    })
    
    # Calculate strain risk score
    predictor = UrbanStrainPredictor()
    data_processed = predictor._engineer_features(data)
    strain_scores = predictor.create_strain_target(data_processed)
    data['strain_risk_score'] = strain_scores
    
    data['risk_category'] = pd.cut(
        data['strain_risk_score'],
        bins=[0, 25, 50, 75, 100],
        labels=['Low', 'Medium', 'High', 'Critical']
    )
    
    return data

def main():
    """Main dashboard function"""
    
    # Header
    st.title("🏙️ Urban Infrastructure Strain Prediction Dashboard")
    st.markdown("""
    This dashboard helps urban planners and policymakers identify cities at risk of infrastructure strain
    due to rapid population growth outpacing infrastructure capacity by 2030.
    """)
    
    # Sidebar controls
    st.sidebar.header("Dashboard Controls")
    
    # Load data
    with st.spinner("Loading data..."):
        df = load_sample_data()
    
    # Sidebar filters
    st.sidebar.subheader("Filters")
    
    # Risk category filter
    risk_categories = st.sidebar.multiselect(
        "Select Risk Categories",
        options=df['risk_category'].unique(),
        default=df['risk_category'].unique()
    )
    
    # Population size filter
    pop_range = st.sidebar.slider(
        "Urban Population Range (millions)",
        min_value=0.5,
        max_value=15.0,
        value=(0.5, 15.0),
        step=0.5
    )
    
    # Growth rate filter
    growth_range = st.sidebar.slider(
        "Urban Growth Rate (%)",
        min_value=-1.0,
        max_value=10.0,
        value=(-1.0, 10.0),
        step=0.1
    )
    
    # Apply filters
    filtered_df = df[
        (df['risk_category'].isin(risk_categories)) &
        (df['urban_population'] >= pop_range[0] * 1e6) &
        (df['urban_population'] <= pop_range[1] * 1e6) &
        (df['urban_growth_rate'] >= growth_range[0]) &
        (df['urban_growth_rate'] <= growth_range[1])
    ]
    
    # Main content
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            "Cities Analyzed", 
            len(filtered_df),
            delta=None
        )
    
    with col2:
        critical_cities = len(filtered_df[filtered_df['risk_category'] == 'Critical'])
        st.metric(
            "Critical Risk Cities", 
            critical_cities,
            delta=f"{critical_cities/len(filtered_df)*100:.1f}%" if len(filtered_df) > 0 else "0%"
        )
    
    with col3:
        avg_growth = filtered_df['urban_growth_rate'].mean()
        st.metric(
            "Avg Growth Rate", 
            f"{avg_growth:.1f}%",
            delta=None
        )
    
    with col4:
        avg_risk = filtered_df['strain_risk_score'].mean()
        st.metric(
            "Avg Risk Score", 
            f"{avg_risk:.1f}",
            delta=None
        )
    
    # Tabs for different views
    tab1, tab2, tab3, tab4 = st.tabs(["🗺️ Global Map", "📊 Risk Analysis", "🏆 Top Risk Cities", "📈 Trends"])
    
    with tab1:
        st.header("Global Urban Strain Risk Map")
        
        # Create world map
        fig = px.scatter_geo(
            filtered_df,
            lat="latitude",
            lon="longitude",
            size="urban_population",
            color="strain_risk_score",
            hover_name="city",
            hover_data={
                'country': True,
                'urban_population': ':,.0f',
                'urban_growth_rate': ':.1f',
                'strain_risk_score': ':.1f',
                'risk_category': True
            },
            color_continuous_scale="RdYlBu_r",
            size_max=50,
            title="Cities by Infrastructure Strain Risk"
        )
        
        fig.update_layout(
            geo=dict(
                showframe=False,
                showcoastlines=True,
                projection_type='equirectangular'
            ),
            height=600
        )
        
        st.plotly_chart(fig, use_container_width=True)
    
    with tab2:
        st.header("Risk Analysis")
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Risk category distribution
            risk_dist = filtered_df['risk_category'].value_counts()
            fig_pie = px.pie(
                values=risk_dist.values,
                names=risk_dist.index,
                title="Distribution of Risk Categories",
                color_discrete_map={
                    'Low': '#2E8B57',
                    'Medium': '#FFD700', 
                    'High': '#FF6347',
                    'Critical': '#DC143C'
                }
            )
            st.plotly_chart(fig_pie, use_container_width=True)
        
        with col2:
            # Risk score distribution
            fig_hist = px.histogram(
                filtered_df,
                x="strain_risk_score",
                nbins=20,
                title="Distribution of Risk Scores",
                color_discrete_sequence=['#1f77b4']
            )
            fig_hist.update_layout(
                xaxis_title="Strain Risk Score",
                yaxis_title="Number of Cities"
            )
            st.plotly_chart(fig_hist, use_container_width=True)
        
        # Correlation analysis
        st.subheader("Factor Correlation Analysis")
        
        correlation_cols = [
            'strain_risk_score', 'urban_growth_rate', 'population_density',
            'gdp_per_capita', 'access_to_water_pct', 'co2_per_capita'
        ]
        
        corr_matrix = filtered_df[correlation_cols].corr()
        
        fig_corr = px.imshow(
            corr_matrix,
            text_auto=True,
            aspect="auto",
            title="Correlation Matrix of Key Factors",
            color_continuous_scale="RdBu"
        )
        
        st.plotly_chart(fig_corr, use_container_width=True)
    
    with tab3:
        st.header("Top Risk Cities")
        
        # Top 20 cities by risk
        top_cities = filtered_df.nlargest(20, 'strain_risk_score')
        
        # Bar chart of top cities
        fig_bar = px.bar(
            top_cities,
            x="strain_risk_score",
            y="city",
            orientation='h',
            color="risk_category",
            title="Top 20 Cities by Infrastructure Strain Risk",
            color_discrete_map={
                'Low': '#2E8B57',
                'Medium': '#FFD700',
                'High': '#FF6347', 
                'Critical': '#DC143C'
            }
        )
        
        fig_bar.update_layout(
            yaxis={'categoryorder': 'total ascending'},
            height=600
        )
        
        st.plotly_chart(fig_bar, use_container_width=True)
        
        # Detailed table
        st.subheader("Detailed Risk Assessment")
        
        display_cols = [
            'city', 'country', 'risk_category', 'strain_risk_score',
            'urban_population', 'urban_growth_rate', 'gdp_per_capita',
            'population_density', 'access_to_water_pct'
        ]
        
        styled_df = top_cities[display_cols].copy()
        styled_df['urban_population'] = styled_df['urban_population'].apply(lambda x: f"{x:,.0f}")
        styled_df['urban_growth_rate'] = styled_df['urban_growth_rate'].apply(lambda x: f"{x:.1f}%")
        styled_df['gdp_per_capita'] = styled_df['gdp_per_capita'].apply(lambda x: f"${x:,.0f}")
        styled_df['population_density'] = styled_df['population_density'].apply(lambda x: f"{x:,.0f}")
        styled_df['access_to_water_pct'] = styled_df['access_to_water_pct'].apply(lambda x: f"{x:.1f}%")
        styled_df['strain_risk_score'] = styled_df['strain_risk_score'].apply(lambda x: f"{x:.1f}")
        
        st.dataframe(
            styled_df,
            use_container_width=True,
            hide_index=True
        )
    
    with tab4:
        st.header("Trends and Insights")
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Growth rate vs Risk score
            fig_scatter = px.scatter(
                filtered_df,
                x="urban_growth_rate",
                y="strain_risk_score",
                size="urban_population",
                color="risk_category",
                title="Urban Growth Rate vs Strain Risk",
                hover_name="city",
                color_discrete_map={
                    'Low': '#2E8B57',
                    'Medium': '#FFD700',
                    'High': '#FF6347',
                    'Critical': '#DC143C'
                }
            )
            
            fig_scatter.update_layout(
                xaxis_title="Urban Growth Rate (%)",
                yaxis_title="Strain Risk Score"
            )
            
            st.plotly_chart(fig_scatter, use_container_width=True)
        
        with col2:
            # GDP per capita vs Risk
            fig_gdp = px.scatter(
                filtered_df,
                x="gdp_per_capita",
                y="strain_risk_score",
                size="urban_population",
                color="risk_category",
                title="GDP per Capita vs Strain Risk",
                hover_name="city",
                color_discrete_map={
                    'Low': '#2E8B57',
                    'Medium': '#FFD700',
                    'High': '#FF6347',
                    'Critical': '#DC143C'
                }
            )
            
            fig_gdp.update_layout(
                xaxis_title="GDP per Capita ($)",
                yaxis_title="Strain Risk Score"
            )
            
            st.plotly_chart(fig_gdp, use_container_width=True)
        
        # Key insights
        st.subheader("Key Insights")
        
        insights = []
        
        high_risk_cities = len(filtered_df[filtered_df['risk_category'].isin(['High', 'Critical'])])
        total_cities = len(filtered_df)
        
        insights.append(f"• {high_risk_cities} out of {total_cities} cities ({high_risk_cities/total_cities*100:.1f}%) are at high or critical risk")
        
        high_growth_cities = len(filtered_df[filtered_df['urban_growth_rate'] > 5])
        insights.append(f"• {high_growth_cities} cities have growth rates above 5% annually")
        
        low_gdp_high_risk = len(filtered_df[
            (filtered_df['gdp_per_capita'] < 10000) & 
            (filtered_df['risk_category'].isin(['High', 'Critical']))
        ])
        insights.append(f"• {low_gdp_high_risk} cities with low GDP per capita are at high risk")
        
        water_access_risk = len(filtered_df[
            (filtered_df['access_to_water_pct'] < 80) & 
            (filtered_df['risk_category'].isin(['High', 'Critical']))
        ])
        insights.append(f"• {water_access_risk} high-risk cities have limited water access (<80%)")
        
        for insight in insights:
            st.markdown(insight)
    
    # Footer
    st.markdown("---")
    st.markdown("""
    **Data Sources**: NASA Earthdata, World Bank Open Data API, UN World Urbanization Prospects  
    **Methodology**: Machine learning models combining population growth, infrastructure capacity, and environmental factors  
    **Purpose**: Supporting data-driven urban planning aligned with UN SDG 11 (Sustainable Cities and Communities)
    """)

if __name__ == "__main__":
    main()
