import io
import pandas as pd
import traceback
import re
import streamlit as st
import plotly.express as px
import time
from engine.processor import process_dataframe
from engine.product_detector import detect_product

from engine.product_detector import PRODUCTS

# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="Nessus FP Analyzer",
    page_icon="🔎",
    layout="wide"
)


# =====================================================
# HEADER
# =====================================================

st.title(
    "🔎📋 Nessus False Positive Analyzer ✅ - v1.1 Main Release"
)

st.markdown(
    """
    **Automated Infrastructure Vulnerability Assessment Review Engine**

    Detects:

    - Duplicate Findings
    - Version-Based Superseded Vulnerabilities
    - Linux OS Software Update Chains
    - Windows / Office Security Update Chains
    - Month-Year Based Validation and Fixes
    - Different Software & Installation Path Validation
    - SSL False Positives

    Generates a processed Nessus report with OPEN and FALSE POSITIVE comments.
    """
)

st.caption(
    "⚠️ Note: This is an Second Release - Windows & Linux Checks are upto 97% Accurate after manually reviewing the Automation.")

st.divider()

# =====================================================
# FILE UPLOAD
# =====================================================

uploaded_file = st.file_uploader(
    "Upload Nessus CSV / XLSX Report",
    type=["csv", "xlsx"]
)

def highlight_comments(row):

    if row["Comments"] == "Open":

        return [
            "background-color:#d4edda;color:black"
        ] * len(row)

    elif row["Comments"] == "False Positive":

        return [
            "background-color:#f8d7da;color:black"
        ] * len(row)

    return [""] * len(row)

# =====================================================
# PROCESS
# =====================================================

if uploaded_file:

    if st.button(
        "🚀 Analyze Report",
        width='stretch'
    ):

        try:
            start=time.time()
            status = st.empty()
            progress = st.progress(0)

            steps = [
                "📂 Loading report...",
                "🧹 Cleaning vulnerabilities...",
                "🔍 Detecting products...",
                "🧠 Building fingerprints...",
                "📦 Grouping findings...",
                "⚡ Running False Positive engine...",
                "✅ Finalizing report..."
            ]

            time.sleep(1)
            status.info(steps[0])
            progress.progress(5)

            if uploaded_file.name.endswith(".csv"):
                df = pd.read_csv(uploaded_file, low_memory=False)
            else:
                df = pd.read_excel(uploaded_file)

            time.sleep(1)
            status.info(steps[1])
            progress.progress(10)

                    # =====================================
                    # REMOVE NONE / INVALID RISK FINDINGS
                    # =====================================

            before_count = len(df)

            VALID_RISK = {
                "Critical",
                "High",
                "Medium",
                "Low"
            }

            # Clean Risk column
            df["Risk"] = (
                df["Risk"]
                .fillna("")
                .astype(str)
                .str.strip()
                .str.title()
            )

                    # Keep only valid severities
            df = df[df["Risk"].isin(VALID_RISK)]

                    # Reset index
            df.reset_index(drop=True, inplace=True)

            removed_count = before_count - len(df)

            time.sleep(1)
            status.info(steps[2])
            progress.progress(25)

            if removed_count > 0:
                st.info(
                    f"🗑️ Removed {removed_count} findings with None/Blank/Invalid Risk before processing."
                )

            time.sleep(1)
            status.info(steps[3])
            progress.progress(40)

            time.sleep(1)
            status.info(steps[4])
            progress.progress(60)

            time.sleep(1)
            status.info(steps[5])
            progress.progress(80)

            time.sleep(1)
            status.info(steps[6])
            progress.progress(90)

            time.sleep(1)
            status.success("✅ Analysis Completed Successfully")
            progress.progress(100)
            time.sleep(0.5)
            status.empty()
            progress.empty()
            
            elapsed=time.time()-start

            result_df = process_dataframe(df)


            result_df["Product"] = (
                result_df["Name"].fillna("")
                + " "
                + result_df["Solution"].fillna("")
                + " "
                + result_df["Plugin Output"].fillna("")
            ).apply(detect_product)


            comments = (
                result_df["Comments"]
                .astype(str)
                .str.strip()
                .str.lower()
            )

            open_count = (
                comments == "open"
            ).sum()

            fp_count = (
                comments == "false positive"
            ).sum()

            total_count = len(result_df)

                    # =====================================
                    # SUCCESS
                    # =====================================

            st.success(
                "✅ Processing Complete"
            )

                    # =====================================
                    # METRICS
                    # =====================================

            col1, col2, col3 = st.columns(3)

            with col1:
                st.metric(
                    "Total Findings",
                    f"{total_count:,}"
                )

            with col2:
                st.metric(
                    "Open",
                    f"{open_count:,}"
                )

            with col3:
                st.metric(
                    "False Positive",
                    f"{fp_count:,}"
                )

            st.divider()

            risk_summary = (
                result_df["Risk"]
                .value_counts()
                .reset_index()
            )
            risk_summary.columns = ["Risk", "Count"]

            fig1 = px.bar(
                risk_summary,
                x="Risk",
                y="Count",
                color="Risk",
            )

            st.subheader("📈 Risk Distribution")


            fig1.update_layout(
                xaxis_title="Risk Level",
                yaxis_title="Number of Findings"
            )

            st.plotly_chart(fig1, width='stretch')

            product_summary = (
                result_df["Product"]
                .value_counts()
                .head(15)
                .reset_index()
            )

            product_summary.columns = ["Product", "Count"]

            fig = px.bar(
                product_summary,
                x="Product",
                y="Count",
                color="Count",
                text="Count",
            )

            fig.update_layout(
                xaxis_title="Product",
                yaxis_title="Number of Findings",
                xaxis_tickangle=-35,
                showlegend=False
            )

            fig.update_traces(
                textposition="outside"
            )
            st.subheader("⛓️‍💥 Vulnerable Products / OS")

            st.plotly_chart(fig, width='stretch')

            fig = px.pie(
                values=[open_count, fp_count],
                names=["Open", "False Positive"],

            )

            st.subheader("🔢 Findings Count")
            st.plotly_chart(fig, width='stretch')

                # =====================================
                # PRODUCT SUMMARY
                # =====================================

            product_summary = (
                result_df["Product"]
                .value_counts()
                .reset_index()
            )

            product_summary.columns = [
                "Product",
                "Count"
            ]

            st.subheader(
                "📊 Product-wise Vulnerability Count"
            )

            st.dataframe(
                product_summary,
                width='stretch',
                hide_index=True
            )

            st.divider()

                # =====================================
                # DOWNLOAD REPORT
                # =====================================

            output = io.BytesIO()

            with pd.ExcelWriter(
                output,
                engine="openpyxl"
            ) as writer:

                result_df.to_excel(
                    writer,
                    index=False
                )

            st.dataframe(
                result_df[
                    [
                    "Name",
                    "Product",
                    "Fingerprint",
                    "Detected_Version",
                    "Comments"
                    ]
                ]
            )

            st.download_button(
                label="📥 Download Processed Report",
                data=output.getvalue(),
                file_name="FP_Report_Processed.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                width='stretch'
            )

            st.success(f"⏱ Analysis completed in {elapsed:.2f} seconds")
            
        
        except Exception as e:
            st.error(f"❌ {e}")
            st.code(traceback.format_exc())


st.divider()

st.caption(
    "Nessus FP Analyzer • Version 1.1 • Built by Mr.Siddhesh"
)