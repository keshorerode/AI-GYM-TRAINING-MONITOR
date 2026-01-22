import cv2
import json
from process_frame_squats_test import ProcessFrame
from thresholds import get_thresholds_beginner  # Adjust if your thresholds are elsewhere
from datetime import datetime

# Set these for your test
VIDEO_PATH = 'squats_correct_3.mp4'  # Change to your test video file
# Automatically set TRUE_LABEL based on filename
if 'squats_correct' in VIDEO_PATH.lower():
    TRUE_LABEL = 'correct'
elif 'squats_incorrect' in VIDEO_PATH.lower():
    TRUE_LABEL = 'incorrect'
else:
    TRUE_LABEL = 'incorrect'  # Default if not specified in name

# Initialize pose estimation and ProcessFrame
# Initialize pose estimation and ProcessFrame
import mediapipe as mp
mp_pose = mp.solutions.pose
pose = mp_pose.Pose(min_detection_confidence=0.5, min_tracking_confidence=0.5)
thresholds = get_thresholds_beginner()
process_frame = ProcessFrame(thresholds,TRUE_LABEL)
process_frame.true_label = TRUE_LABEL  # Add this attribute for logging

cap = cv2.VideoCapture(VIDEO_PATH)

fourcc = cv2.VideoWriter_fourcc(*'mp4v')
out_path = VIDEO_PATH.replace('.mp4', '_result.mp4')
fps = cap.get(cv2.CAP_PROP_FPS)
width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
out = cv2.VideoWriter(out_path, fourcc, fps, (width, height))
while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break
    frame, _ = process_frame.process(frame, pose)
    correct_count = process_frame.state_tracker.get('SQUAT_COUNT', 0)
    incorrect_count = process_frame.state_tracker.get('IMPROPER_SQUAT', 0)
    cv2.putText(frame, f'Correct: {correct_count}', (30, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)
    cv2.putText(frame, f'Incorrect: {incorrect_count}', (30, 100), cv2.FONT_HERSHEY_SIMPLEX, 1, (0,0,255), 2)
    
    out.write(frame)
    # Optionally show frame: cv2.imshow('Test', frame)
    # if cv2.waitKey(1) & 0xFF == ord('q'):
    #     break

cap.release()
# ...existing code...
out.release()
# cv2.destroyAllWindows()
print(f"Result video saved as {out_path}")
# cv2.destroyAllWindows()

# After running, check exercise_log_analysis1.json for results
print(f"Test complete for {VIDEO_PATH} with true_label={TRUE_LABEL}.")
print("Check exercise_log_analysis1.json for confusion matrix entries.")
