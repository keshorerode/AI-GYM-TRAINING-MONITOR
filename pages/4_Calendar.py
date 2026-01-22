import streamlit as st
from streamlit_calendar import calendar
import json
from datetime import datetime, timedelta
from Homepage import set_sidebar_visibility  
from collections import defaultdict

st.set_page_config(page_title="Workout Calendar", page_icon="💪")

# Custom CSS for enhanced styling
st.markdown("""
<style>
.workout-stats {
    display: flex;
    justify-content: space-around;
    margin: 20px 0;
}
.stat-card {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    color: white;
    padding: 15px;
    border-radius: 10px;
    text-align: center;
    flex: 1;
    margin: 0 10px;
}
.stat-number {
    font-size: 2rem;
    font-weight: bold;
}
.stat-label {
    font-size: 0.9rem;
    opacity: 0.9;
}
.legend {
    display: flex;
    justify-content: center;
    gap: 20px;
    margin: 20px 0;
    flex-wrap: wrap;
}
.legend-item {
    display: flex;
    align-items: center;
    padding: 8px 12px;
    border-radius: 20px;
    background: rgba(0,0,0,0.05);
}
.legend-dot {
    width: 12px;
    height: 12px;
    border-radius: 50%;
    margin-right: 8px;
}
</style>
""", unsafe_allow_html=True)

# ✅ Ensure session state has a default value
if "transferred_variable" not in st.session_state:
    st.session_state["transferred_variable"] = "[]"

# ✅ Load transferred events
try:
    transferred_value = st.session_state["transferred_variable"]
    events = json.loads(transferred_value or "[]")
except (json.JSONDecodeError, TypeError):
    events = []

# Load exercise log
try:
    with open('exercise_log.json', 'r') as f:
        logs = json.load(f)
except Exception:
    logs = []

# Aggregate counts per date and exercise
exercise_counts = defaultdict(lambda: defaultdict(int))
for entry in logs:
    date = entry.get('date')
    exercise = entry.get('exercise')
    if date and exercise:
        exercise_counts[date][exercise] += 1

# Calculate workout statistics
total_workout_days = len(exercise_counts)
total_exercises = sum(sum(exercises.values()) for exercises in exercise_counts.values())
current_month = datetime.now().strftime('%Y-%m')
current_month_workouts = len([date for date in exercise_counts.keys() if date.startswith(current_month)])

# Display workout statistics
st.title("💪 Workout Calendar Dashboard")

# Statistics cards
col1, col2, col3 = st.columns(3)
with col1:
    st.markdown(f"""
    <div class="stat-card">
        <div class="stat-number">{total_workout_days}</div>
        <div class="stat-label">Total Workout Days</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class="stat-card">
        <div class="stat-number">{total_exercises}</div>
        <div class="stat-label">Total Exercises</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div class="stat-card">
        <div class="stat-number">{current_month_workouts}</div>
        <div class="stat-label">This Month</div>
    </div>
    """, unsafe_allow_html=True)

# Legend
st.markdown("""
<div class="legend">
    <div class="legend-item">
        <div class="legend-dot" style="background-color: #28a745;"></div>
        <span>Workout Day</span>
    </div>
    <div class="legend-item">
        <div class="legend-dot" style="background-color: #ffc107;"></div>
        <span>Light Workout (1-2 exercises)</span>
    </div>
    <div class="legend-item">
        <div class="legend-dot" style="background-color: #dc3545;"></div>
        <span>Intense Workout (5+ exercises)</span>
    </div>
    <div class="legend-item">
        <div class="legend-dot" style="background-color: #6c757d;"></div>
        <span>Rest Day</span>
    </div>
</div>
""", unsafe_allow_html=True)

# Create workout events for calendar visualization
workout_events = []
for date, exercises in exercise_counts.items():
    total_exercises_count = sum(exercises.values())
    
    # Determine workout intensity and color
    if total_exercises_count >= 5:
        color = "#dc3545"  # Red for intense workouts
        title = f"💪 Intense Workout ({total_exercises_count} exercises)"
    elif total_exercises_count >= 3:
        color = "#28a745"  # Green for regular workouts
        title = f"🏃‍♂️ Workout ({total_exercises_count} exercises)"
    else:
        color = "#ffc107"  # Yellow for light workouts
        title = f"🚶‍♂️ Light Workout ({total_exercises_count} exercises)"
    
    workout_events.append({
        "title": title,
        "start": date,
        "backgroundColor": color,
        "borderColor": color,
        "allDay": True,
        "extendedProps": {
            "exercises": dict(exercises),
            "totalCount": total_exercises_count
        }
    })

# Combine existing events with workout events
all_events = events + workout_events

mode = st.selectbox(
    "Calendar Mode:",
    (
        "daygrid",
        "timegrid",
        "timeline",
        "resource-daygrid",
        "resource-timegrid",
        "resource-timeline",
        "list",
        "multimonth",
    ),
)

calendar_resources = [
    {"id": "a", "building": "Building A", "title": "Room A"},
    {"id": "b", "building": "Building A", "title": "Room B"},
    {"id": "c", "building": "Building B", "title": "Room C"},
    {"id": "d", "building": "Building B", "title": "Room D"},
    {"id": "e", "building": "Building C", "title": "Room E"},
    {"id": "f", "building": "Building C", "title": "Room F"},
]

calendar_options = {
    "editable": True,
    "navLinks": True,
    "resources": calendar_resources,
    "selectable": True,
    "height": 600,
}

# Get today's date in YYYY-MM-DD format
today_str = datetime.now().strftime('%Y-%m-%d')

if "resource" in mode:
    if mode == "resource-daygrid":
        calendar_options.update({
            "initialDate": today_str,
            "initialView": "resourceDayGridDay",
            "resourceGroupField": "building",
        })
    elif mode == "resource-timeline":
        calendar_options.update({
            "headerToolbar": {
                "left": "today prev,next",
                "center": "title",
                "right": "resourceTimelineDay,resourceTimelineWeek,resourceTimelineMonth",
            },
            "initialDate": today_str,
            "initialView": "resourceTimelineDay",
            "resourceGroupField": "building",
        })
    elif mode == "resource-timegrid":
        calendar_options.update({
            "initialDate": today_str,
            "initialView": "resourceTimeGridDay",
            "resourceGroupField": "building",
        })
else:
    if mode == "daygrid":
        calendar_options.update({
            "headerToolbar": {
                "left": "today prev,next",
                "center": "title",
                "right": "dayGridDay,dayGridWeek,dayGridMonth",
            },
            "initialDate": today_str,
            "initialView": "dayGridMonth",
        })
    elif mode == "timegrid":
        calendar_options.update({"initialView": "timeGridWeek"})
    elif mode == "timeline":
        calendar_options.update({
            "headerToolbar": {
                "left": "today prev,next",
                "center": "title",
                "right": "timelineDay,timelineWeek,timelineMonth",
            },
            "initialDate": today_str,
            "initialView": "timelineMonth",
        })
    elif mode == "list":
        calendar_options.update({
            "initialDate": today_str,
            "initialView": "listMonth",
        })
    elif mode == "multimonth":
        calendar_options.update({"initialView": "multiMonthYear"})

# ✅ Enhanced calendar with workout visualization
state = calendar(
    events=all_events,
    options=calendar_options,
    custom_css="""
    .fc-event-title { 
        color: white !important; 
        font-weight: bold;
        text-shadow: 0 1px 2px rgba(0,0,0,0.3);
    }
    .fc-event-past { opacity: 0.8; }
    .fc-event-time { font-style: italic; }
    .fc-toolbar-title { font-size: 2rem; }
    .fc-daygrid-event {
        border-radius: 4px;
        padding: 2px 4px;
    }
    .fc-event {
        border-width: 2px;
    }
    .fc-day-today {
        background-color: rgba(255, 193, 7, 0.1) !important;
        border: 2px solid #ffc107 !important;
    }
    .fc-daygrid-day-number {
        font-weight: bold;
    }
    """,
    callbacks=["dateClick", "eventClick", "eventChange", "eventsSet"],
    key=mode,
)

# ✅ Handle dateClick -> show workout details
clicked_date = st.session_state.get('calendar_clicked_date', None)
if state.get("callback") == "dateClick":
    if "dateClick" in state and "date" in state["dateClick"]:
        from datetime import datetime, timedelta
        iso_date = state["dateClick"]["date"]
        try:
            dt = datetime.fromisoformat(iso_date.replace('Z', '+00:00'))
            local_dt = dt + timedelta(hours=5, minutes=30)
            clicked_date = local_dt.strftime('%Y-%m-%d')
            st.session_state['calendar_clicked_date'] = clicked_date
        except Exception:
            import re
            match = re.match(r"(\d{4}-\d{2}-\d{2})", iso_date)
            if match:
                clicked_date = match.group(1)
                st.session_state['calendar_clicked_date'] = clicked_date
            else:
                clicked_date = None
    elif "dateClick" in state and "dateStr" in state["dateClick"]:
        clicked_date = state["dateClick"]["dateStr"]
        st.session_state['calendar_clicked_date'] = clicked_date

# Handle eventClick -> show detailed workout info
if state.get("callback") == "eventClick" and "eventClick" in state:
    event_date = state["eventClick"]["event"]["start"]
    if isinstance(event_date, str):
        # Extract date from string
        import re
        match = re.match(r"(\d{4}-\d{2}-\d{2})", event_date)
        if match:
            clicked_date = match.group(1)
            st.session_state['calendar_clicked_date'] = clicked_date

show_date = clicked_date if clicked_date else today_str

# Enhanced workout details display
st.markdown("---")
col1, col2 = st.columns([2, 1])

with col1:
    st.header(f"📅 Workout Details for {show_date}")
    exercises = exercise_counts.get(show_date, {})
    
    # Load improper counts for accuracy calculation
    improper_counts = defaultdict(int)
    for entry in logs:
        if entry.get('date') == show_date and entry.get('exercise') and entry.get('type') == 'improper':
            improper_counts[entry['exercise']] += 1

    if exercises:
        total_exercises = sum(exercises.values())
        st.success(f"🎉 Great job! You completed {total_exercises} exercises on this day.")
        
        # Exercise breakdown
        for exercise, count in exercises.items():
            improper = improper_counts.get(exercise, 0)
            total = count + improper
            accuracy = (count / total * 100) if total > 0 else 0
            
            col_ex1, col_ex2, col_ex3 = st.columns([3, 1, 1])
            with col_ex1:
                st.write(f"**{exercise}**")
            with col_ex2:
                st.write(f"{count} reps")
            with col_ex3:
                if accuracy < 70:
                    st.write(f"🔴 {accuracy:.0f}%")
                elif accuracy < 90:
                    st.write(f"🟡 {accuracy:.0f}%")
                else:
                    st.write(f"🟢 {accuracy:.0f}%")
    else:
        st.info("🛌 This was a rest day. No exercises logged.")
        st.write("Rest days are important for recovery! 💤")

with col2:
    # Weekly summary
    st.subheader("📊 Weekly Summary")
    from datetime import datetime, timedelta
    
    try:
        current_date = datetime.strptime(show_date, '%Y-%m-%d')
        week_start = current_date - timedelta(days=current_date.weekday())
        
        weekly_workouts = 0
        weekly_exercises = 0
        
        for i in range(7):
            day = (week_start + timedelta(days=i)).strftime('%Y-%m-%d')
            if day in exercise_counts:
                weekly_workouts += 1
                weekly_exercises += sum(exercise_counts[day].values())
        
        st.metric("Workout Days", weekly_workouts, delta=f"out of 7")
        st.metric("Total Exercises", weekly_exercises)
        
        if weekly_workouts >= 5:
            st.success("🔥 Amazing week!")
        elif weekly_workouts >= 3:
            st.success("💪 Good week!")
        elif weekly_workouts >= 1:
            st.warning("📈 Keep it up!")
        else:
            st.info("🎯 Let's get moving!")
            
    except:
        pass

# ✅ Save updated events from calendar back to session_state
if state.get("eventsSet") is not None:
    # Filter out workout events to keep only user-created events
    user_events = [event for event in state["eventsSet"]["events"] 
                   if not (event.get("title", "").startswith("💪") or 
                          event.get("title", "").startswith("🏃‍♂️") or 
                          event.get("title", "").startswith("🚶‍♂️"))]
    st.session_state["transferred_variable"] = json.dumps(user_events)

# Optional: Show monthly progress
with st.expander("📈 Monthly Progress", expanded=False):
    current_month = datetime.now().strftime('%Y-%m')
    monthly_data = {}
    
    for date, exercises in exercise_counts.items():
        if date.startswith(current_month):
            day = int(date.split('-')[2])
            monthly_data[day] = sum(exercises.values())
    
    if monthly_data:
        st.line_chart(monthly_data)
        avg_daily = sum(monthly_data.values()) / len(monthly_data)
        st.write(f"Average exercises per workout day: {avg_daily:.1f}")
    else:
        st.write("No workout data for this month yet.")

# Debug info (collapsible)
# with st.expander("🔧 Debug Information", expanded=False):
#     st.write("📌 Current state:", state)
#     st.write("📌 Saved events:", json.loads(st.session_state["transferred_variable"]))

# st.markdown("## API reference")
# st.help(calendar)