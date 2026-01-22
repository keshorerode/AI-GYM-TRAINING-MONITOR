import numpy as np

def get_thresholds_beginner():
    """
    Get angle thresholds for pushup detection and form analysis.
    Uses same structure as original squat system for compatibility.
    """
    OFFSET_THRESH = 35.0
    INACTIVE_THRESH = 15.0
    CNT_FRAME_THRESH = 50

    ELBOW_VERT = {
    'NORMAL': [46, 160],   # s1 (top)
    'TRANS': [30, 45],     # s2 (mid)
    'PASS': [0, 29]       # s3 (bottom)
}
    SHOULDER_THRESH = [0, 50]
    BODY_THRESH = [0, 100]
    HIP_THRESH = [0, 10]
    KNEE_THRESH = [0, 80, 95]
    ANKLE_THRESH = [0, 45]

    thresholds = {
        'ELBOW_VERT': ELBOW_VERT,
        'SHOULDER_THRESH': SHOULDER_THRESH,
        'BODY_THRESH': BODY_THRESH,
        'HIP_THRESH': HIP_THRESH,
        'KNEE_THRESH': KNEE_THRESH,
        'ANKLE_THRESH': ANKLE_THRESH,
        'OFFSET_THRESH': OFFSET_THRESH,
        'INACTIVE_THRESH': INACTIVE_THRESH,
        'CNT_FRAME_THRESH': CNT_FRAME_THRESH
    }
    return thresholds

def get_thresholds_pro():
    """
    Get stricter angle thresholds for advanced pushup practitioners.
    """
    OFFSET_THRESH = 25.0
    INACTIVE_THRESH = 10.0
    CNT_FRAME_THRESH = 30

    ELBOW_VERT = {
        'NORMAL': [80, 100],   # s1 (top)
        'TRANS': [70, 79],     # s2 (mid)
        'PASS': [45, 69]       # s3 (bottom)
    }
    SHOULDER_THRESH = [35, 55]
    BODY_THRESH = [165, 195]
    HIP_THRESH = [15, 35]
    KNEE_THRESH = [75, 85, 90]
    ANKLE_THRESH = 35

    thresholds = {
        'ELBOW_VERT': ELBOW_VERT,
        'SHOULDER_THRESH': SHOULDER_THRESH,
        'BODY_THRESH': BODY_THRESH,
        'HIP_THRESH': HIP_THRESH,
        'KNEE_THRESH': KNEE_THRESH,
        'ANKLE_THRESH': ANKLE_THRESH,
        'OFFSET_THRESH': OFFSET_THRESH,
        'INACTIVE_THRESH': INACTIVE_THRESH,
        'CNT_FRAME_THRESH': CNT_FRAME_THRESH
    }
    return thresholds
