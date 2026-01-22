import os
import cv2
import json
import numpy as np
import mediapipe as mp

# Path to your test images and COCO annotation file
IMG_DIR = 'test/squats'
COCO_ANN_PATH = os.path.join(IMG_DIR, '_annotations.coco.json')

# Load COCO annotations
with open(COCO_ANN_PATH, 'r') as f:
    coco = json.load(f)

# Build image_id to filename mapping
img_id_to_file = {img['id']: img['file_name'] for img in coco['images']}

# Build image_id to ground-truth keypoints mapping
gt_keypoints = {}
for ann in coco['annotations']:
    if 'keypoints' in ann:
        img_id = ann['image_id']
        # COCO keypoints: [x1, y1, v1, x2, y2, v2, ...] (v=visibility)
        kps = ann['keypoints']
        # Only use visible keypoints (v > 0)
        points = [(kps[i], kps[i+1]) for i in range(0, len(kps), 3) if kps[i+2] > 0]
        gt_keypoints[img_id] = points

# Initialize MediaPipe Pose
mp_pose = mp.solutions.pose
pose = mp_pose.Pose(static_image_mode=True)

def pck_score(pred, gt, threshold=10):
    correct = 0
    total = min(len(pred), len(gt))
    for p, g in zip(pred, gt):
        if np.linalg.norm(np.array(p) - np.array(g)) < threshold:
            correct += 1
    return correct / total * 100 if total > 0 else 0

scores = []
for img_id, gt_kps in gt_keypoints.items():
    img_file = img_id_to_file[img_id]
    img_path = os.path.join(IMG_DIR, img_file)
    image = cv2.imread(img_path)
    if image is None:
        continue
    results = pose.process(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
    if results.pose_landmarks:
        pred_kps = [(lm.x * image.shape[1], lm.y * image.shape[0]) for lm in results.pose_landmarks.landmark]
        # Only compare up to the number of ground-truth keypoints
        score = pck_score(pred_kps[:len(gt_kps)], gt_kps)
        scores.append(score)

if scores:
    print(f'Mean PCK accuracy: {np.mean(scores):.2f}%')
else:
    print('No keypoints found for accuracy calculation. Check your annotation file.')
