import pandas as pd
import numpy as np
import joblib
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression

# ==========================================
# 1. DATA GENERATION (Matching App Requirements)
# ==========================================
institutes = ['IIT Bombay', 'IIT Delhi', 'IIT Madras', 'IIT Kharagpur', 'NIT Trichy', 'NIT Warangal']
programs = ['CSE', 'ECE', 'EEE', 'MECH', 'Civil']
categories = ['GEN', 'OBC', 'SC', 'ST']

np.random.seed(42)
n_samples = 1000

data = []
for _ in range(n_samples):
    inst = np.random.choice(institutes)
    prog = np.random.choice(programs)
    cat = np.random.choice(categories)
    
    # Generate rank based on category logic
    base_rank = 100 if 'IIT' in inst else 1000
    if cat == 'GEN': factor = 1
    elif cat == 'OBC': factor = 1.5
    elif cat == 'SC': factor = 3
    else: factor = 5
    
    rank = int(base_rank * factor + np.random.randint(0, 100))
    
    data.append([inst, prog, cat, rank])

df = pd.DataFrame(data, columns=['Institute', 'Program', 'Category', 'Rank'])

# ==========================================
# 2. PREPROCESSING
# ==========================================
# Encode Categorical Data
le_institute = LabelEncoder()
le_program = LabelEncoder()
le_category = LabelEncoder()

df['Institute_Encoded'] = le_institute.fit_transform(df['Institute'])
df['Program_Encoded'] = le_program.fit_transform(df['Program'])
df['Category_Encoded'] = le_category.fit_transform(df['Category'])

# Features (X) and Targets (y)
# The App only asks for Rank and Category, so we only use those as features
X = df[['Rank', 'Category_Encoded']]
y_inst = df['Institute_Encoded']
y_prog = df['Program_Encoded']

# Split Data
X_train, X_test, y_inst_train, y_inst_test, y_prog_train, y_prog_test = train_test_split(
    X, y_inst, y_prog, test_size=0.2, random_state=42
)

# ==========================================
# 3. MODEL TRAINING
# ==========================================
models = {
    'KNN': KNeighborsClassifier(n_neighbors=5),
    'Decision Tree': DecisionTreeClassifier(random_state=42),
    'Random Forest': RandomForestClassifier(n_estimators=100, random_state=42),
    'Logistic Regression': LogisticRegression(max_iter=1000)
}

accuracies = {}

print("Training models...")

for name, model in models.items():
    # Clone model for Institute and Program to avoid refitting issues
    inst_model = model.__class__(**model.get_params())
    prog_model = model.__class__(**model.get_params())
    
    # Train Institute Predictor
    inst_model.fit(X_train, y_inst_train)
    inst_acc = inst_model.score(X_test, y_inst_test)
    
    # Train Program Predictor
    prog_model.fit(X_train, y_prog_train)
    prog_acc = prog_model.score(X_test, y_prog_test)
    
    # Save Models
    joblib.dump(inst_model, f'{name.lower().replace(" ", "_")}_inst.pkl')
    joblib.dump(prog_model, f'{name.lower().replace(" ", "_")}_prog.pkl')
    
    # Store Accuracies
    accuracies[f'{name.lower().replace(" ", "_")}_inst'] = inst_acc
    accuracies[f'{name.lower().replace(" ", "_")}_prog'] = prog_acc
    
    print(f"{name}: Inst Acc={inst_acc:.2f}, Prog Acc={prog_acc:.2f}")

# ==========================================
# 4. SAVE ENCODERS & ACCURACIES
# ==========================================
joblib.dump(le_institute, 'le_institute.pkl')
joblib.dump(le_program, 'le_program.pkl')
joblib.dump(le_category, 'le_category.pkl')
joblib.dump(accuracies, 'accuracies.pkl')

print("\nAll models saved successfully!")
print("You can now run 'streamlit run app.py'")