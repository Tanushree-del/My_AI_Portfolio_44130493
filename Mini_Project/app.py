import os
import re
import pandas as pd
import streamlit as st
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(page_title="Event Registration Insight & Mailer", layout="wide")
st.title("🎓 Event Registration Insight & Mailer")
st.markdown("Analyze event attendance with **Pandas** and draft safe, personalized emails with **Groq AI**.")

# --- 1. API KEY SETUP ---
api_key = None
if "GROQ_API_KEY" in st.secrets:
    api_key = st.secrets["GROQ_API_KEY"]
elif os.getenv("GROQ_API_KEY"):
    api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    st.error("⚠️ GROQ_API_KEY not found! Please add it to `.streamlit/secrets.toml` (local) or Streamlit Cloud Secrets.")
    st.stop()

client = Groq(api_key=api_key)
MODEL_NAME = "llama-3.3-70b-versatile"

REQUIRED_COLUMNS = [
    "reg_id", "event_name", "department", "year_of_study",
    "registered_on", "attended", "feedback_score"
]

# --- 2. CSV UPLOAD & VALIDATION ---
uploaded_file = st.file_uploader("Upload `event_registrations.csv`", type=["csv"])

if uploaded_file is not None:
    try:
        df = pd.read_csv(uploaded_file)
    except Exception as e:
        st.error(f"❌ Error reading CSV file: {e}")
        st.stop()

    if df.empty:
        st.error("❌ The uploaded CSV file is empty.")
        st.stop()

    missing_cols = [col for col in REQUIRED_COLUMNS if col not in df.columns]
    if missing_cols:
        st.error(f"❌ Missing required columns: {', '.join(missing_cols)}")
        st.stop()

    # Clean data types safely
    df["attended_clean"] = df["attended"].astype(str).str.strip().str.lower()
    df["is_attended"] = df["attended_clean"] == "yes"
    df["feedback_score"] = pd.to_numeric(df["feedback_score"], errors="coerce")

    st.subheader("📋 Dataset Preview")
    st.dataframe(df[REQUIRED_COLUMNS].head(15), use_container_width=True)

    # --- 3. PANDAS ANALYTICS DASHBOARD ---
    st.divider()
    st.subheader("📊 Attendance & Feedback Dashboard (Computed via Pandas)")

    total_regs = len(df)
    total_attended = int(df["is_attended"].sum())
    overall_att_rate = round((total_attended / total_regs) * 100, 1) if total_regs > 0 else 0.0
    overall_avg_fb = round(df["feedback_score"].mean(), 2) if df["feedback_score"].notna().any() else 0.0

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Registrations", total_regs)
    col2.metric("Total Attended", total_attended)
    col3.metric("Overall Attendance Rate", f"{overall_att_rate}%")
    col4.metric("Avg Feedback Score", f"{overall_avg_fb} / 5" if overall_avg_fb > 0 else "N/A")

    # Group by Event
    event_summary = df.groupby("event_name").agg(
        Registrations=("reg_id", "count"),
        Attended=("is_attended", "sum"),
        Avg_Feedback=("feedback_score", "mean")
    ).reset_index()
    event_summary["Attendance_Rate_%"] = ((event_summary["Attended"] / event_summary["Registrations"]) * 100).round(1)
    event_summary["Avg_Feedback"] = event_summary["Avg_Feedback"].round(2).fillna(0.0)

    # Group by Department
    dept_summary = df.groupby("department").agg(
        Registrations=("reg_id", "count"),
        Attended=("is_attended", "sum"),
        Avg_Feedback=("feedback_score", "mean")
    ).reset_index()
    dept_summary["Attendance_Rate_%"] = ((dept_summary["Attended"] / dept_summary["Registrations"]) * 100).round(1)
    dept_summary["Avg_Feedback"] = dept_summary["Avg_Feedback"].round(2).fillna(0.0)

    c1, c2 = st.columns(2)
    with c1:
        st.markdown("**By Event**")
        st.dataframe(event_summary, use_container_width=True)
        st.bar_chart(event_summary.set_index("event_name")["Attendance_Rate_%"])
    with c2:
        st.markdown("**By Department**")
        st.dataframe(dept_summary, use_container_width=True)
        st.bar_chart(dept_summary.set_index("department")["Attendance_Rate_%"])

    # --- 4. AI FEATURE 1: HOD ONE-PARAGRAPH REPORT ---
    st.divider()
    st.subheader("📝 One-Paragraph HOD Report Generator")

    report_scope = st.selectbox("Select Event for HOD Report", ["All Events"] + sorted(df["event_name"].unique().tolist()))

    if st.button("Generate HOD Report"):
        if report_scope == "All Events":
            r_reg, r_att, r_rate, r_fb = total_regs, total_attended, overall_att_rate, (overall_avg_fb if overall_avg_fb > 0 else "N/A (0 attendees)")
        else:
            row = event_summary[event_summary["event_name"] == report_scope].iloc[0]
            r_reg = int(row["Registrations"])
            r_att = int(row["Attended"])
            r_rate = row["Attendance_Rate_%"]
            r_fb = row["Avg_Feedback"] if r_att > 0 else "N/A (0 attendees)"

        hod_prompt = (
            f"You are an academic event coordinator assistant. Write a concise, professional one-paragraph summary "
            f"report for the Head of Department (HOD) based strictly on these computed metrics:\n"
            f"- Event/Scope: {report_scope}\n"
            f"- Total Registrations: {r_reg}\n"
            f"- Total Attended: {r_att}\n"
            f"- Attendance Rate: {r_rate}%\n"
            f"- Average Feedback Score: {r_fb}\n\n"
            f"Do not invent numbers. Keep it formal, objective, and under 100 words."
        )

        try:
            with st.spinner("Generating HOD Report via Groq..."):
                response = client.chat.completions.create(
                    model=MODEL_NAME,
                    messages=[{"role": "user", "content": hod_prompt}],
                    temperature=0.3,
                )
                report_text = response.choices[0].message.content.strip()
                if not report_text:
                    st.warning("⚠️ AI returned an empty response. Please try again.")
                else:
                    st.success("Report Generated:")
                    st.write(report_text)
        except Exception as e:
            st.error(f"❌ Groq API Error: {e}")

    # --- 5. AI FEATURE 2: TARGETED EMAIL DRAFTER WITH PLACEHOLDER CHECK ---
    st.divider()
    st.subheader("✉️ Targeted Email Drafter & Placeholder Check")

    col_e1, col_e2, col_e3 = st.columns(3)
    with col_e1:
        email_type = st.selectbox(
            "Select Email Type",
            ["Thank-You (Attended)", "We-Missed-You (Absent)", "Invite (New Event)"]
        )
    with col_e2:
        selected_event = st.selectbox("Select Event", sorted(df["event_name"].unique().tolist()))
    with col_e3:
        selected_dept = st.selectbox("Select Department", sorted(df["department"].unique().tolist()))

    new_event_name = ""
    if email_type == "Invite (New Event)":
        new_event_name = st.text_input("Enter Upcoming Event Name", value="Advanced Prompt Engineering Summit")

    sample_student_name = st.text_input("Sample Student Name for Local Preview Fill", value="Ananya Sharma")

    if st.button("Draft & Verify Email"):
        subset = df[(df["event_name"] == selected_event) & (df["department"] == selected_dept)]
        if email_type == "Thank-You (Attended)":
            target_count = len(subset[subset["is_attended"]])
        elif email_type == "We-Missed-You (Absent)":
            target_count = len(subset[~subset["is_attended"]])
        else:
            target_count = len(subset)

        st.info(f"📌 Target Audience Count (computed via Pandas): **{target_count}** student(s) in **{selected_dept}** for **{selected_event}**.")

        invite_instruction = f'inviting them to the upcoming "{new_event_name}"' if email_type == "Invite (New Event)" else ""

        email_prompt = (
            f"Draft a {email_type} email for college students regarding the event '{{event}}' for the '{{department}}' department {invite_instruction}.\n"
            f"Tone guidelines:\n"
            f"- Thank-You (Attended): Warm, appreciative, encouraging continued learning.\n"
            f"- We-Missed-You (Absent): Polite, welcoming, sharing that resources are available without sounding accusatory.\n"
            f"- Invite (New Event): Exciting, clear call-to-action to register.\n\n"
            f"CRITICAL RULE: You MUST include the exact placeholders {{name}}, {{event}}, and {{department}} in your draft. "
            f"Do NOT include any real names, emails, or personal details. Return only the Subject line and Email Body."
        )

        try:
            with st.spinner("Drafting email via Groq..."):
                response = client.chat.completions.create(
                    model=MODEL_NAME,
                    messages=[{"role": "user", "content": email_prompt}],
                    temperature=0.4,
                )
                raw_draft = response.choices[0].message.content.strip()

                if not raw_draft:
                    st.warning("⚠️ AI returned an empty email draft.")
                else:
                    event_to_fill = new_event_name if (email_type == "Invite (New Event)" and new_event_name) else selected_event
                    filled_email = (
                        raw_draft
                        .replace("{name}", sample_student_name)
                        .replace("{event}", event_to_fill)
                        .replace("{department}", selected_dept)
                    )

                    unfilled = re.findall(r"\{[^{}]+\}", filled_email)

                    tab1, tab2 = st.tabs(["✅ Final Filled Preview", "🔒 Raw AI Template (Before Python Fill)"])
                    with tab1:
                        if unfilled:
                            st.error(f"❌ Placeholder Check Failed! Unfilled placeholders found: {', '.join(set(unfilled))}")
                        else:
                            st.success("✅ Placeholder Check Passed: All placeholders safely filled in Python (0 unfilled tags).")
                        st.text_area("Final Email Output", filled_email, height=250)

                    with tab2:
                        st.caption("Notice how only abstract placeholders were handled by the LLM:")
                        st.code(raw_draft, language="markdown")

        except Exception as e:
            st.error(f"❌ Groq API Error: {e}")
else:
    st.info("👆 Please upload your `event_registrations.csv` file to begin.")
