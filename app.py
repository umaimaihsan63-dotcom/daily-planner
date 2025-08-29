import streamlit as st
import datetime

# --- App Title ---
st.title("🕌 Daily Planner with Prayer Times")

# --- User Inputs ---
st.subheader("Enter Your Daily Info")

wake_time = st.time_input("Wake-up Time", value=datetime.time(5, 0))
sleep_time = st.time_input("Sleep Time", value=datetime.time(22, 0))

# Prayer Times (you can adjust manually for now)
fajr = st.time_input("Fajr Time", value=datetime.time(5, 0))
dhuhr = st.time_input("Dhuhr Time", value=datetime.time(12, 30))
asr = st.time_input("Asr Time", value=datetime.time(16, 0))
maghrib = st.time_input("Maghrib Time", value=datetime.time(18, 45))
isha = st.time_input("Isha Time", value=datetime.time(20, 0))

# --- Tasks Planner ---
st.subheader("Add Your Tasks")
task1 = st.text_input("Task 1")
task2 = st.text_input("Task 2")
task3 = st.text_input("Task 3")

# --- Show Planner ---
st.subheader("📅 Your Daily Plan")
st.write(f"🌅 Wake up at **{wake_time}**")
st.write(f"🕌 Fajr: {fajr}")
st.write(f"☀️ Dhuhr: {dhuhr}")
st.write(f"🌤️ Asr: {asr}")
st.write(f"🌇 Maghrib: {maghrib}")
st.write(f"🌌 Isha: {isha}")
st.write(f"🌙 Sleep at **{sleep_time}**")

st.markdown("---")
st.write("✅ **Your Tasks Today:**")
if task1: st.write("- " + task1)
if task2: st.write("- " + task2)
if task3: st.write("- " + task3)
