# Get thresholds for advanced mode
def get_thresholds_advanced():
    _ANGLE_HIP_KNEE_VERT = {
        'NORMAL': (0, 32),
        'TRANS': (35, 65),
        'PASS': (85, 95)
    }
    thresholds = {
        'HIP_KNEE_VERT': _ANGLE_HIP_KNEE_VERT,
        'HIP_THRESH': [18, 50],
        'ANKLE_THRESH': 20,
        'KNEE_THRESH': [50, 85, 95],
        'OFFSET_THRESH': 35.0,
        'INACTIVE_THRESH': 15.0,
        'CNT_FRAME_THRESH': 50
    }
    return thresholds

def get_thresholds_pushup():
    return {
        'ELBOW_BENT': 70,         # Angle at bottom of pushup (degree)
        'ELBOW_EXTENDED': 155,    # Angle at top of pushup (degree)
        'ELBOW_MAX': 120,         # If above, feedback: "Bend more"
        'BODY_STRAIGHT': 160,     # If less, feedback: "Straighten body"
        'FLARE_THRESH': 80        # If Y-diff (elbow-shoulder) >, feedback: "Elbows flared"
    }

# Get thresholds for beginner mode
def get_thresholds_beginner():

    _ANGLE_HIP_KNEE_VERT = {
                            'NORMAL' : (0,  32),
                            'TRANS'  : (35, 65),
                            'PASS'   : (70, 95)
                           }    

        
    thresholds = {
                    'HIP_KNEE_VERT': _ANGLE_HIP_KNEE_VERT,

                    'HIP_THRESH'   : [10, 50],
                    'ANKLE_THRESH' : 45,
                    'KNEE_THRESH'  : [50, 70, 95],

                    'OFFSET_THRESH'    : 35.0,
                    'INACTIVE_THRESH'  : 15.0,

                    'CNT_FRAME_THRESH' : 50
                            
                }

    return thresholds


# Get thresholds for intermediate mode
def get_thresholds_intermediate():
    _ANGLE_HIP_KNEE_VERT = {
        'NORMAL': (0, 32),
        'TRANS': (35, 65),
        'PASS': (75, 95)
    }
    thresholds = {
        'HIP_KNEE_VERT': _ANGLE_HIP_KNEE_VERT,
        'HIP_THRESH': [12, 50],
        'ANKLE_THRESH': 40,
        'KNEE_THRESH': [50, 75, 95],
        'OFFSET_THRESH': 35.0,
        'INACTIVE_THRESH': 15.0,
        'CNT_FRAME_THRESH': 50
    }
    return thresholds



# Get thresholds for beginner mode
def get_thresholds_pro():

    _ANGLE_HIP_KNEE_VERT = {
                            'NORMAL' : (0,  32),
                            'TRANS'  : (35, 65),
                            'PASS'   : (80, 95)
                           }    

        
    thresholds = {
                    'HIP_KNEE_VERT': _ANGLE_HIP_KNEE_VERT,

                    'HIP_THRESH'   : [15, 50],
                    'ANKLE_THRESH' : 30,
                    'KNEE_THRESH'  : [50, 80, 95],

                    'OFFSET_THRESH'    : 35.0,
                    'INACTIVE_THRESH'  : 15.0,

                    'CNT_FRAME_THRESH' : 50
                            
                 }
                 
    return thresholds