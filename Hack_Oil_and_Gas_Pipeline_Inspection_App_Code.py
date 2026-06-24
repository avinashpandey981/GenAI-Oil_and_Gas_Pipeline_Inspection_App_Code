# Import python packages
import streamlit as st
from snowflake.snowpark.context import get_active_session
import pandas as pd
import plotly.express as px
import base64
import pydeck as pdk
from datetime import datetime

st.set_page_config(layout="wide")

session = get_active_session()

def get_base64_of_bin_file(png_file):
    with open(png_file, "rb") as f:
        data = f.read()
    return base64.b64encode(data).decode()


def insert_logo_in_sidebar(logo_path):
    logo_base64 = get_base64_of_bin_file(logo_path)
    logo_html = f"""
    <div class="sidebar-logo">
        <img src="data:image/png;base64,{logo_base64}" style="width: 100%; height: auto; margin-bottom: 10px;" />
    </div>
    """
    st.sidebar.markdown(logo_html, unsafe_allow_html=True)

def set_sidebar_bg(png_file):
    bin_str = get_base64_of_bin_file(png_file)
    sidebar_style = f"""
    <style>
    /* Remove top margin/padding from sidebar */
    section[data-testid="stSidebar"] > div:first-child {{
        padding-top: 0 !important;
        margin-top: 0 !important;
    }}

    /* Background image */
    [data-testid="stSidebar"] {{
        background-image: url("data:image/png;base64,{bin_str}");
        background-size: cover;
        background-position: center;
        background-repeat: no-repeat;
    }}

    /* Logo styling */
    .sidebar-logo {{
        position: fixed;
        top: 0;
        left: 0;
        right: 0;
        width: 30px;
        padding: 0;
        margin: 0;
        z-index: 100;
    }}
    </style>
    """
    st.markdown(sidebar_style, unsafe_allow_html=True)


# st.sidebar.header("Pipeline Inspection")
st.sidebar.markdown(
"""
<h1 style='margin-bottom: 0.2rem;text-align: center; color: white;'>Pipeline Inspection</h1>
<hr style='margin-top: 0.2rem; border: none; height: 1.5px; background-color: white;' />
""",
unsafe_allow_html=True
)

def set_stage(stage):
    st.session_state.stage = stage
    
if "stage" not in st.session_state:
        st.session_state.stage = 1
    
with st.sidebar:
        st.button(label="**🏠︎ Overview**", on_click=set_stage, args=(1,),use_container_width=True)
        st.button(label="**ılı Dashboard**", on_click=set_stage, args=(2,),use_container_width=True)
        st.button(label="**⚙︎ Smart Q&A**", on_click=set_stage, args=(3,),use_container_width=True)

set_sidebar_bg("bg2_oil.jpg") 

if st.session_state.stage == 1:
    st.title("🛰️ Pipeline Inspection App")
    st.markdown(
    """
    <hr style='margin-top: 0.2rem; border: none; height: 1.5px; background-color: black;' />
    """,
    unsafe_allow_html=True
    )
    # st.info("""
    
    # This SIS application provides an intelligent, automated system for **monitoring and inspecting oil and gas pipelines** using high-resolution **drone imagery** combined with **AI-driven analysis**. The images, captured across geographically diverse regions including **Utah and Colorado**, are processed to identify early warning signs of **pipeline vulnerabilities** such as **vegetation encroachment**, **terrain instability**, **corrosion exposure**, **unauthorized construction**, and **water-related threats**. Each drone image is automatically tagged with precise **latitude and longitude** coordinates and analyzed in real-time using **native Snowflake Cortex AI functions**.
    
    # Traditional pipeline monitoring methods are often **manual, expensive, and inconsistent**, leaving large sections of critical infrastructure at risk. This app addresses those limitations by delivering a **scalable, consistent, and automated approach**. With the ability to process and analyze hundreds of drone images in minutes, the solution enables **early detection of safety and environmental risks**, ensures **regulatory compliance**, and supports **data-driven maintenance planning**. It empowers field engineers, asset managers, and operations teams to make informed decisions with **greater speed and accuracy**.
    
    # Built entirely on the **Snowflake Data Cloud**, this platform uses a suite of **native AI functions**. The **`AI_COMPLETE`** function extracts accurate **geospatial metadata** (latitude and longitude) directly from image content, while **`AI_CLASSIFY`** categorizes visual indicators like **corrosion**, **vegetation density**, **soil erosion**, and **encroachments**. Supporting utilities like **`REGEXP_SUBSTR`** and **`RESULT_SCAN(LAST_QUERY_ID())`** enable seamless parsing and staging of AI output into structured, queryable formats. Results are presented through an intuitive **Streamlit dashboard**, featuring **dynamic scorecards**, **distribution charts**, and **interactive geospatial maps**, helping stakeholders monitor pipeline health and performance in real-time with confidence.
    # """)


    # st.image("workflow.png", use_container_width = True)

    def get_base64_image(image_path):
        with open(image_path, "rb") as f:
            data = f.read()
        return base64.b64encode(data).decode()
    
    # Call the function
    image_base64 = get_base64_image("workflow.png") 
    
    st.markdown(f"""
    <div style="background-color: #e0f0ff; padding: 20px; border-left: 5px solid #2b8dbf; border-radius: 8px;">
    <p style="font-size: 16px; line-height: 1.6;">
    This SIS application provides an intelligent, automated system for <b>monitoring and inspecting oil and gas pipelines</b> using high-resolution <b>drone imagery</b> combined with <b>AI-driven analysis</b>. The images, captured across geographically diverse regions, provide critical inspection and quality control insights along the <b>Utah and Colorado Oil Corridor</b>, these images are processed to identify early warning signs of <b>pipeline vulnerabilities</b> such as <b>vegetation encroachment</b>, <b>terrain instability</b>, <b>corrosion exposure</b>, <b>unauthorized construction</b>, and <b>water-related threats</b>. Each drone image is automatically tagged with precise <b>latitude and longitude</b> coordinates and analyzed in real-time using <b>native Snowflake Cortex AI functions</b>.

Traditional pipeline monitoring methods are often <b>manual, expensive, and inconsistent</b>, leaving large sections of critical infrastructure at risk. This app addresses those limitations by delivering a <b>scalable, consistent, and automated approach</b>. With the ability to process and analyze hundreds of drone images in minutes, the solution enables <b>early detection of safety and environmental risks</b>, ensures <b>regulatory compliance</b>, and supports <b>data-driven maintenance planning</b>. It empowers field engineers, asset managers, and operations teams to make informed decisions with <b>greater speed and accuracy</b>.

Built entirely on the <b>Snowflake Data Cloud</b>, this platform uses a suite of <b>native AI functions</b>. The <code>AI_COMPLETE</code> function extracts accurate <b>geospatial metadata</b> (latitude and longitude) directly from image content, while <code>AI_CLASSIFY</code> categorizes visual indicators like <b>corrosion</b>, <b>vegetation density</b>, <b>soil erosion</b>, and <b>encroachments</b>. Supporting utilities like <code>REGEXP_SUBSTR</code> enable seamless parsing and staging of AI output into structured, queryable formats. Results are presented through an intuitive <b>Streamlit dashboard</b>, featuring <b>dynamic scorecards</b>, <b>distribution charts</b>, and <b>interactive geospatial maps</b>, helping stakeholders monitor pipeline health and performance in real-time with confidence. The application also includes an intelligent AI assistant, enabling users to interactively query insights derived from the drone imagery.
    </p>
    
<img src="data:image/png;base64,{image_base64}" style="width: 100%; margin-bottom: 15px; border-radius: 6px;" />
</div>
    """, unsafe_allow_html=True)





if st.session_state.stage == 2:

    # Write directly to the app
    col1, col2 = st.columns([7,1])
    col1.title("Pipeline Monitoring Dashboard")

    today = datetime.now().strftime("%B %d, %Y")
    
    col2.write("")
    col2.write("")
    col2.markdown(f"**📅 Date:** {today}")
    st.markdown(
    """
    <hr style='margin-top: 0.2rem; border: none; height: 1.5px; background-color: black;' />
    """,
    unsafe_allow_html=True
    ) 

    
    
    df = session.table("DRONE_INSPECTION_RESULTS").to_pandas() 
    
    
    # -------------------------------
    # Scorecards
    # -------------------------------
    
    
    # col1, col2, col3, col4, col5 = st.columns(5)
    
    # col1.metric("📷 Total Images", len(df))
    # col2.metric("🌿 Dense Vegetation", df[df['VEGETATION_LEVEL'] == 'Dense'].shape[0])
    # col3.metric("⚠️ Exposed Pipelines", df[df['CORROSION_EXPOSURE'] == 'Exposed'].shape[0])
    # col4.metric("🌊 Water Issues", df[df['WATER_LOGGING'].isin(['Standing Water', 'Erosion Visible'])].shape[0])
    # col5.metric("🚧 RoW Violations", df[df['ROW_VIOLATION'] != 'Clear'].shape[0])
    
    # st.markdown("---")

    # Calculate Metrics for Scorecards
    total_images = len(df)
    dense_vegetation = df[df['VEGETATION_LEVEL'] == 'Dense'].shape[0]
    exposed_pipelines = df[df['CORROSION_EXPOSURE'] == 'Exposed'].shape[0]
    water_issues = df[df['WATER_LOGGING'].isin(['Standing Water', 'Erosion Visible'])].shape[0]
    row_violations = df[df['ROW_VIOLATION'] != 'Clear'].shape[0]
    
    with st.container(border=True):
        st.markdown(f"""
            <style>
                .scorecard {{
                    display: flex;
                    justify-content: space-around;
                    text-align: center;
                    flex-wrap: wrap;
                }}
                .card {{
                    background: linear-gradient(135deg, #1f2937, #4b5563);
                    color: white;
                    padding: 20px;
                    margin: 10px;
                    border-radius: 15px;
                    width: 18%;
                    font-size: 20px;
                    box-shadow: 4px 4px 15px rgba(0,0,0,0.3);
                    transition: transform 0.3s ease-in-out;
                }}
                .card:hover {{
                    transform: scale(1.05);
                    box-shadow: 6px 6px 20px rgba(0,0,0,0.4);
                }}
                .icon {{
                    width: 30px;
                    height: 30px;
                    margin-bottom: 10px;
                }}
            </style>
            <div class="scorecard">
                <div class="card">
                    <img src="https://img.icons8.com/ios-filled/50/ffffff/camera.png" class="icon"/>
                    Total Images<br> <b>{total_images}</b>
                </div>
                <div class="card">
                    <img src="https://img.icons8.com/ios-filled/50/ffffff/plant-under-rain.png" class="icon"/>
                    Dense Vegetation<br> <b>{dense_vegetation}</b>
                </div>
                <div class="card">
                    <img src="https://img.icons8.com/ios-filled/50/ffffff/warning-shield.png" class="icon"/>
                    Exposed Pipelines<br> <b>{exposed_pipelines}</b>
                </div>
                <div class="card">
                    <img src="https://img.icons8.com/ios-filled/50/ffffff/floods.png" class="icon"/>
                    Water Issues<br> <b>{water_issues}</b>
                </div>
                <div class="card">
                    <img src="https://img.icons8.com/ios-filled/50/ffffff/under-construction.png" class="icon"/>
                    RoW Violations<br> <b>{row_violations}</b>
                </div>
            </div>
        """, unsafe_allow_html=True)
        st.write("")
    
    st.markdown("---")

    
    
    # -------------------------------
    # Charts
    # -------------------------------
    
    # Optional: consistent chart title style
    st.markdown("""
        <style>
            .chart-title {
                font-size: 18px;
                font-weight: 600;
                color: black;
                padding: 6px 12px;
                border-radius: 8px;
                margin-bottom: 8px;
                text-align: center;
            }
        </style>
    """, unsafe_allow_html=True)

    custom_colors = [
        "#1f2937",  # dark slate (primary bg)
        "#3b82f6",  # vibrant blue
        "#60a5fa",  # sky blue
        "#4b5563",  # gray
        # "#93c5fd",  # light blue
        "#6b7280",  # slate gray
    ]
    
    # Row 1
    col1, col2, Extra = st.columns(3)
    
    with col1:
        with st.container(border=True):
            st.markdown('<div class="chart-title">Vegetation Encroachment</div>', unsafe_allow_html=True)
            fig1 = px.histogram(df, x="VEGETATION_LEVEL", color="VEGETATION_LEVEL", color_discrete_sequence=custom_colors)
            st.plotly_chart(fig1, use_container_width=True)
    
    with col2:
        with st.container(border=True):
            st.markdown('<div class="chart-title">Terrain Stability</div>', unsafe_allow_html=True)
            terrain_counts = df["TERRAIN_STABILITY"].value_counts().reset_index()
            terrain_counts.columns = ["TERRAIN_STABILITY", "COUNT"]
            
            fig2 = px.pie(
                terrain_counts,
                names="TERRAIN_STABILITY",
                values="COUNT",
                hole=0.4,
                color="TERRAIN_STABILITY",
                color_discrete_sequence=custom_colors,
            )
            
            fig2.update_traces(textinfo='label+percent', textposition='inside')
            st.plotly_chart(fig2, use_container_width=True)


    with Extra:
        with st.container(border=True):
            st.markdown('<div class="chart-title">Water Pooling / Erosion</div>', unsafe_allow_html=True)
            fig5 = px.pie(
                df,
                names="WATER_LOGGING",
                color="WATER_LOGGING",
                hole=0.4,
                color_discrete_sequence=custom_colors
            )
            fig5.update_traces(textinfo='label+percent', textposition='inside')
            st.plotly_chart(fig5, use_container_width=True)
        
    # Row 2
    col3, col4 = st.columns(2)
    
    with col3:
        with st.container(border=True):
            st.markdown('<div class="chart-title">Pipeline Exposure / Corrosion</div>', unsafe_allow_html=True)
            fig3 = px.histogram(df, x="CORROSION_EXPOSURE", color="CORROSION_EXPOSURE", color_discrete_sequence=custom_colors)
            st.plotly_chart(fig3, use_container_width=True)
    
    with col4:
        with st.container(border=True):
            st.markdown('<div class="chart-title">Right of Way (RoW) Violations</div>', unsafe_allow_html=True)
            fig4 = px.histogram(df, x="ROW_VIOLATION", color="ROW_VIOLATION", color_discrete_sequence=custom_colors)
            st.plotly_chart(fig4, use_container_width=True)
    
    # Row 3
    col5, col6 = st.columns(2)
    
    # with col5:
    #     with st.container(border=True):
    #         st.markdown('<div class="chart-title">Water Pooling / Erosion</div>', unsafe_allow_html=True)
    #         fig5 = px.pie(
    #             df,
    #             names="WATER_LOGGING",
    #             color="WATER_LOGGING",
    #             hole=0.4,
    #             color_discrete_sequence=custom_colors,
    #             title="💧 Water Pooling / Erosion"
    #         )
    #         fig5.update_traces(textinfo='label+percent', textposition='inside')
    #         st.plotly_chart(fig5, use_container_width=True)

    veg_color_map = {
    "Dense": "#18522e",   # dark green
    "Sparse": "#2f6e47",  # medium green
    "Low": "#4ebf79"      # light green
    }
    # with col6:
    with st.container(border=True):
        st.markdown('<div class="chart-title">Drone Image Locations (By Vegetation)</div>', unsafe_allow_html=True)
        # fig6 = px.scatter_map(
        #     df,
        #     lat="LATITUDE",
        #     lon="LONGITUDE",
        #     color="VEGETATION_LEVEL",
        #     hover_name="RELATIVE_PATH",
        #     zoom=5,
        #     height=400,
        #     color_discrete_map=veg_color_map
        # )
        # fig6.update_traces(marker=dict(size=18)) 
        # fig6.update_layout(mapbox_style="stamen-terrain", margin={"r": 0, "t": 30, "l": 0, "b": 0})
        # st.plotly_chart(fig6, use_container_width=True)

        def vegetation_color(level):
            if level == "Dense":
                return [0, 100, 0, 200]      # Dark green with higher opacity
            elif level == "Sparse":
                return [34, 139, 34, 160]    # Medium green
            elif level == "low":
                return [144, 238, 144, 120]  # Light green
            else:
                return [200, 200, 200, 100]  # Default gray
        
        df["COLOR"] = df["VEGETATION_LEVEL"].apply(vegetation_color)
    
        layer = pdk.Layer(
            "ScatterplotLayer",
            data=df,
            get_position='[LONGITUDE, LATITUDE]',
            get_color='COLOR',
            get_radius=20000,
            pickable=True,  # 🔸 This enables hover
        )
        
        # Define tooltip
        tooltip = {
            "html": "<b>Image:</b> {RELATIVE_PATH}<br/>"
                    "<b>Vegetation:</b> {VEGETATION_LEVEL}",
            "style": {
                "backgroundColor": "steelblue",
                "color": "white",
                "fontSize": "12px"
            }
        }
        
        # View config
        view_state = pdk.ViewState(
            latitude=df["LATITUDE"].mean(),
            longitude=df["LONGITUDE"].mean(),
            zoom=6,
            pitch=40,
        )
        
        # Plot
        st.pydeck_chart(pdk.Deck(
            map_style='mapbox://styles/mapbox/satellite-streets-v11',
            initial_view_state=view_state,
            layers=[layer],
            tooltip=tooltip
        ))


if st.session_state.stage == 3:
    st.title("Smart Q&A")
    st.markdown(
    """
    <hr style='margin-top: 0.2rem; border: none; height: 1.5px; background-color: black;' />
    """,
    unsafe_allow_html=True
    ) 
    with st.spinner("Thinking with AI_SUMMARIZE_AGG"):
        today = datetime.now().strftime("%B %d, %Y")

        st.markdown(f"#### 📝 Overall Summary of Utah-Colorado Oil Pipeline Corridor Analysis (As of {today}))")

        summary = session.sql(f"""WITH classification_summary AS (
                      SELECT
                        CONCAT(
                          'Image ', relative_path, ': ',
                          'Vegetation is ', vegetation_level, ', ',
                          'Terrain is ', terrain_stability, ', ',
                          'Corrosion state is ', corrosion_exposure, ', ',
                          'RoW status is ', row_violation, ', ',
                          'Water logging is ', water_logging
                        ) AS summary_text
                      FROM HACKATHON.PUBLIC.DRONE_INSPECTION_RESULTS
                    )
                    SELECT AI_SUMMARIZE_AGG(summary_text)
                    FROM classification_summary;""").to_pandas()
    
        summary_text = summary.iloc[0, 0]  # Extract summary string from the first row and column
    
        
        st.markdown(f"""
        <div style="
            background-color: #e8f4fd;
            padding: 20px;
            border-left: 5px solid #1d70b8;
            border-radius: 8px;
            font-size: 16px;
            line-height: 1.6;">
        {summary_text}
        </div>
        """, unsafe_allow_html=True)

        st.write("")
        
        # Get all available images from the stage (as relative paths)
        image_df = session.sql("SELECT DISTINCT relative_path FROM HACKATHON.PUBLIC.DRONE_INSPECTION_RESULTS order by 1").to_pandas()
        image_list = image_df["RELATIVE_PATH"].tolist()
        
        # UI: Dropdown to select image
        selected_image = st.selectbox("📸 Select Image to View/Query (From Stage):", image_list)
        
        # Step 1: Get presigned URL from Snowflake
        presigned_url_query = f"""
            SELECT GET_PRESIGNED_URL('@HACKATHON.PUBLIC.DRONE_IMAGES', '{selected_image}', 3600) AS url
        """
        url_result = session.sql(presigned_url_query).to_pandas()
        image_url = url_result.iloc[0]['URL']

        col1, col2 = st.columns([5,2.5])
        
        with col1:
            st.image(image_url, caption=selected_image, use_container_width=True)
        
        # Column 2: chat prompt
        with col2:
            st.markdown("### 🤖 Ask a Question About the Image")
            user_prompt = st.text_area("Your question:", value="What is the overall condition of the pipeline in this image?" ,placeholder="e.g., Is there corrosion or vegetation encroachment?")
            
            if st.button("Get AI Answer"):
                if not user_prompt.strip():
                    st.warning("Please enter a question.")
                else:
                    query = f"""
                        SELECT AI_COMPLETE(
                            'claude-3-5-sonnet',
                            '{user_prompt}',
                            TO_FILE('@HACKATHON.PUBLIC.DRONE_IMAGES', '{selected_image}')
                        ) AS response
                    """
                    with st.spinner("Thinking with AI_COMPLETE"):
                        result_df = session.sql(query).to_pandas()
                        answer = result_df.iloc[0]["RESPONSE"]
                        # st.success("AI Response:")
                        st.success(f"**{answer}**")

        
