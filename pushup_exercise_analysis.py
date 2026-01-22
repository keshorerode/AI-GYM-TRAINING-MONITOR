import json
import pandas as pd
import numpy as np
from sklearn.metrics import confusion_matrix, accuracy_score, precision_score, recall_score, f1_score, roc_curve, auc
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import ttest_rel

# Load prediction log (assume exercise_log_analysis.json exists)
with open('pushup_exercise_log_analysis.json', 'r') as f:
    data = json.load(f)

# Convert to DataFrame
log_df = pd.DataFrame(data)

# Example: Analyze pushup predictions
exercise = 'Pushup'
ex_df = log_df[log_df['exercise'] == exercise]
y_true = ex_df['true_label']
y_pred = ex_df['predicted_label']

# Confusion Matrix
cm = confusion_matrix(y_true, y_pred, labels=['correct', 'incorrect'])
plt.figure(figsize=(5,4))
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', xticklabels=['correct', 'incorrect'], yticklabels=['correct', 'incorrect'])
plt.title(f'Confusion Matrix: {exercise}')
plt.xlabel('Predicted')
plt.ylabel('Actual')
plt.show()

# Metrics
accuracy = accuracy_score(y_true, y_pred)
precision = precision_score(y_true, y_pred, pos_label='correct')
recall = recall_score(y_true, y_pred, pos_label='correct')
f1 = f1_score(y_true, y_pred, pos_label='correct')
print(f'Accuracy: {accuracy:.2f}')
print(f'Precision: {precision:.2f}')
print(f'Recall: {recall:.2f}')
print(f'F1-score: {f1:.2f}')

# ROC Curve & AUC (requires probability scores)
if 'score' in ex_df.columns:
    fpr, tpr, thresholds = roc_curve(y_true == 'correct', ex_df['score'])
    roc_auc = auc(fpr, tpr)
    plt.figure()
    plt.plot(fpr, tpr, label=f'ROC curve (AUC = {roc_auc:.2f})')
    plt.plot([0, 1], [0, 1], 'k--')
    plt.xlabel('False Positive Rate')
    plt.ylabel('True Positive Rate')
    plt.title(f'ROC Curve: {exercise}')
    plt.legend(loc='lower right')
    plt.show()

# Paired t-test for pose accuracy before/after feedback
if 'pose_accuracy_before' in ex_df.columns and 'pose_accuracy_after' in ex_df.columns:
    t_stat, p_value = ttest_rel(ex_df['pose_accuracy_before'], ex_df['pose_accuracy_after'])
    print(f'Paired t-test: t={t_stat:.2f}, p={p_value:.4f}')
    if p_value < 0.05:
        print('Significant improvement after feedback.')
    else:
        print('No significant improvement after feedback.')
