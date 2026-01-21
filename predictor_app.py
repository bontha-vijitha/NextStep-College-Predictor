# # import streamlit as st
# # import pandas as pd
# # import joblib
# # import numpy as np

# # # Load models and encoders
# # knn_inst = joblib.load('knn_inst.pkl')
# # knn_prog = joblib.load('knn_prog.pkl')
# # dt_inst = joblib.load('dt_inst.pkl')
# # dt_prog = joblib.load('dt_prog.pkl')
# # rf_inst = joblib.load('rf_inst.pkl')
# # rf_prog = joblib.load('rf_prog.pkl')
# # lr_inst = joblib.load('lr_inst.pkl')
# # lr_prog = joblib.load('lr_prog.pkl')

# # le_category = joblib.load('le_category.pkl')
# # le_institute = joblib.load('le_institute.pkl')
# # le_program = joblib.load('le_program.pkl')

# # accuracies = joblib.load('accuracies.pkl')

# # # Streamlit app
# # st.title('College Predictor')

# # st.write('Enter your rank and caste to get college recommendations.')

# # rank = st.number_input('Enter your closing rank:', min_value=1, step=1)
# # caste = st.selectbox('Select your category:', le_category.classes_)

# # if st.button('Predict'):
# #     # Encode inputs
# #     category_encoded = le_category.transform([caste])[0]
# #     input_data = np.array([[rank, category_encoded]])

# #     # Predictions
# #     models = {
# #         'KNN': (knn_inst, knn_prog),
# #         'Decision Tree': (dt_inst, dt_prog),
# #         'Random Forest': (rf_inst, rf_prog),
# #         'Logistic Regression': (lr_inst, lr_prog)
# #     }

# #     st.subheader('Recommendations:')
# #     for model_name, (inst_model, prog_model) in models.items():
# #         inst_pred = le_institute.inverse_transform(inst_model.predict(input_data))[0]
# #         prog_pred = le_program.inverse_transform(prog_model.predict(input_data))[0]
# #         inst_acc = accuracies[f'{model_name.lower().replace(" ", "_")}_inst']
# #         prog_acc = accuracies[f'{model_name.lower().replace(" ", "_")}_prog']
# #         st.write(f'**{model_name}:** College: {inst_pred}, Program: {prog_pred} (Institute Acc: {inst_acc:.2f}, Program Acc: {prog_acc:.2f})')

# #------good
# # import streamlit as st
# # import pandas as pd
# # import numpy as np

# # # --- 1. DATA GENERATION (EXPANDED RANGE) ---
# # @st.cache_data
# # def load_data():
# #     np.random.seed(42)
# #     n_samples = 5000 # Increased samples for more variety
    
# #     institutes = [
# #         'IIT Madras', 'IIT Bombay', 'IIT Delhi', 'IIT Kanpur', 'IIT Kharagpur', 
# #         'IIT Roorkee', 'IIT Guwahati', 'IIT Hyderabad', 'IIT Indore', 'IIT BHU',
# #         'NIT Trichy', 'NIT Warangal', 'NIT Surathkal', 'NIT Allahabad', 'NIT Jaipur',
# #         'NIT Calicut', 'NIT Kurukshetra', 'NIT Silchar', 'NIT Durgapur', 'NIT Jamshedpur'
# #     ]
    
# #     # Realistic Programs
# #     programs = [
# #         'Computer Science and Engineering', 'Electrical Engineering', 'Mechanical Engineering', 
# #         'Civil Engineering', 'Aerospace Engineering', 'Chemical Engineering', 'Metallurgical Engineering',
# #         'Biotechnology', 'Engineering Physics', 'Material Science'
# #     ]
    
# #     categories = ['GEN', 'OBC-NCL', 'SC', 'ST', 'EWS']
# #     quotas = ['OS', 'HS', 'AI'] 
    
# #     data = []
# #     for _ in range(n_samples):
# #         inst = np.random.choice(institutes)
# #         prog = np.random.choice(programs)
# #         cat = np.random.choice(categories)
# #         quota = np.random.choice(quotas)
        
# #         # REALISTIC RANK LOGIC (EXPANDED TO HIGHER RANKS)
        
# #         # IITs generally have better (lower) ranks than NITs
# #         # Added randomness to spread ranks from 1 to 50,000+
# #         if 'IIT' in inst:
# #             base = 200
# #             spread = 40000 # Spread IIT ranks up to ~40k for lower branches/cats
# #         else:
# #             base = 500
# #             spread = 95000 # Spread NIT ranks up to ~95k
            
# #         # Category Multipliers
# #         if cat == 'GEN': factor = 1
# #         elif cat == 'EWS': factor = 1.5
# #         elif cat == 'OBC-NCL': factor = 2.5
# #         elif cat == 'SC': factor = 6
# #         else: factor = 10 # ST has widest range (easiest to get in)
        
# #         # Calculate Closing Rank
# #         closing_rank = int(base * factor + np.random.randint(0, spread))
        
# #         # Opening rank must be lower (better) than closing rank
# #         opening_rank = max(1, closing_rank - np.random.randint(10, 500))
        
# #         data.append([inst, prog, cat, quota, opening_rank, closing_rank])

# #     columns = ['Institute', 'Program', 'Category', 'Quota', 'Opening Rank', 'Closing Rank']
# #     return pd.DataFrame(data, columns=columns)

# # df = load_data()

# # # --- 2. APP INTERFACE ---
# # st.title("College Admission Search (IITs & NITs)")

# # # --- RESET BUTTON ---
# # col1, col2 = st.columns([4, 1])
# # with col2:
# #     if st.button("Reset / Clear"):
# #         st.query_params.clear()
# #         st.rerun()

# # with col1:
# #     st.write("Enter your details below.")

# # # Inputs
# # rank = st.number_input('Enter your Rank:', min_value=1, step=1)
# # category = st.selectbox('Select your Category:', options=['GEN', 'OBC-NCL', 'SC', 'ST', 'EWS'])
# # # Tip to user about search
# # branch = st.text_input('Enter Preferred Branch (Optional - Tip: Try single words like "Computer" or "Mechanical"):')

# # # --- 3. FILTERING LOGIC ---
# # if st.button('Search Colleges'):
    
# #     # Filter 1: Match Category
# #     filtered_df = df[df['Category'] == category]
    
# #     # Filter 2: Match Rank (If user rank is <= Closing Rank, they qualify)
# #     filtered_df = filtered_df[filtered_df['Closing Rank'] >= rank]
    
# #     # Filter 3: Match Branch (if user typed something)
# #     if branch:
# #         # Split input words and remove spaces to be more flexible
# #         # e.g. user types "comp sci", we look for programs containing "comp" OR "sci" (or just check the phrase)
# #         # Simple robust check: remove spaces to compare substrings
# #         search_term = branch.replace(" ", "")
        
# #         # Create a mask: True if program name contains the search term
# #         mask = filtered_df['Program'].str.replace(" ", "").str.contains(search_term, case=False, na=False)
        
# #         temp_df = filtered_df[mask]
        
# #         if len(temp_df) > 0:
# #             filtered_df = temp_df
# #         else:
# #             # If specific match fails, try a loose match on the first word entered
# #             first_word = branch.split()[0]
# #             mask_loose = filtered_df['Program'].str.contains(first_word, case=False, na=False)
# #             temp_df_loose = filtered_df[mask_loose]
            
# #             if len(temp_df_loose) > 0:
# #                 filtered_df = temp_df_loose
# #             else:
# #                 # Fallback
# #                 st.warning(f"No programs found matching '{branch}'. Showing all available colleges instead.")

# #     # Sort results by Closing Rank (Best options first)
# #     filtered_df = filtered_df.sort_values(by='Closing Rank')

# #     # --- 4. DISPLAY RESULTS ---
# #     st.write(f"### Prediction Results ({len(filtered_df)} Options Found)")
    
# #     if len(filtered_df) == 0:
# #         st.warning(f"**No colleges found for Rank {rank} in {category}.**")
# #         st.write("Try a higher rank (e.g., 50,000) or a different category.")
# #     else:
# #         # Display
# #         display_df = filtered_df[['Institute', 'Program', 'Category', 'Closing Rank']].reset_index(drop=True)
# #         st.dataframe(display_df)



# import streamlit as st
# import pandas as pd
# import numpy as np
# from sklearn.model_selection import train_test_split
# from sklearn.preprocessing import LabelEncoder
# from sklearn.neighbors import KNeighborsClassifier
# from sklearn.tree import DecisionTreeClassifier
# from sklearn.ensemble import RandomForestClassifier
# from sklearn.linear_model import LogisticRegression

# # ==========================================
# # 1. DATA GENERATION (Simulated Data)
# # ==========================================
# @st.cache_data
# def load_data():
#     np.random.seed(42)
#     n_samples = 5000 
    
#     institutes = [
#         'IIT Madras', 'IIT Bombay', 'IIT Delhi', 'IIT Kanpur', 'IIT Kharagpur', 
#         'IIT Roorkee', 'IIT Guwahati', 'IIT Hyderabad', 'IIT Indore', 'IIT BHU',
#         'NIT Trichy', 'NIT Warangal', 'NIT Surathkal', 'NIT Allahabad', 'NIT Jaipur',
#         'NIT Calicut', 'NIT Kurukshetra', 'NIT Silchar', 'NIT Durgapur', 'NIT Jamshedpur'
#     ]
    
#     programs = [
#         'Computer Science and Engineering', 'Electrical Engineering', 'Mechanical Engineering', 
#         'Civil Engineering', 'Aerospace Engineering', 'Chemical Engineering', 'Metallurgical Engineering',
#         'Biotechnology', 'Engineering Physics', 'Material Science'
#     ]
    
#     categories = ['GEN', 'OBC-NCL', 'SC', 'ST', 'EWS']
#     quotas = ['OS', 'HS', 'AI'] 
    
#     data = []
#     for _ in range(n_samples):
#         inst = np.random.choice(institutes)
#         prog = np.random.choice(programs)
#         cat = np.random.choice(categories)
#         quota = np.random.choice(quotas)
        
#         if 'IIT' in inst:
#             base = 200
#             spread = 40000 
#         else:
#             base = 500
#             spread = 95000
            
#         if cat == 'GEN': factor = 1
#         elif cat == 'EWS': factor = 1.5
#         elif cat == 'OBC-NCL': factor = 2.5
#         elif cat == 'SC': factor = 6
#         else: factor = 10 
        
#         closing_rank = int(base * factor + np.random.randint(0, spread))
#         opening_rank = max(1, closing_rank - np.random.randint(10, 500))
        
#         data.append([inst, prog, cat, quota, opening_rank, closing_rank])

#     columns = ['Institute', 'Program', 'Category', 'Quota', 'Opening Rank', 'Closing Rank']
#     return pd.DataFrame(data, columns=columns)

# df = load_data()

# # ==========================================
# # 2. TRAIN ML MODELS (Cached for performance)
# # ==========================================
# @st.cache_resource
# def train_models(df):
#     # Preprocessing
#     le_inst = LabelEncoder()
#     le_prog = LabelEncoder()
#     le_cat = LabelEncoder()
    
#     df_encoded = df.copy()
#     df_encoded['Institute_C'] = le_inst.fit_transform(df['Institute'])
#     df_encoded['Program_C'] = le_prog.fit_transform(df['Program'])
#     df_encoded['Category_C'] = le_cat.fit_transform(df['Category'])
    
#     # FIXED: Using the actual column name 'Closing Rank' instead of 'Rank_Closing'
#     X = df_encoded[['Closing Rank', 'Category_C']] 
#     y_inst = df_encoded['Institute_C']
#     y_prog = df_encoded['Program_C']
    
#     X_train, X_test, y_i_train, y_i_test, y_p_train, y_p_test = train_test_split(
#         X, y_inst, y_prog, test_size=0.2, random_state=42
#     )
    
#     models = {
#         'KNN': KNeighborsClassifier(n_neighbors=5),
#         'Decision Tree': DecisionTreeClassifier(random_state=42),
#         'Random Forest': RandomForestClassifier(n_estimators=100, random_state=42),
#         'Logistic Regression': LogisticRegression(max_iter=2000)
#     }
    
#     results = {}
    
#     for name, model in models.items():
#         # Train Institute Predictor
#         m_inst = model.__class__(**model.get_params())
#         m_inst.fit(X_train, y_i_train)
#         acc_inst = m_inst.score(X_test, y_i_test)
        
#         # Train Program Predictor
#         m_prog = model.__class__(**model.get_params())
#         m_prog.fit(X_train, y_p_train)
#         acc_prog = m_prog.score(X_test, y_p_test)
        
#         results[name] = {
#             'model_inst': m_inst,
#             'model_prog': m_prog,
#             'acc_inst': acc_inst,
#             'acc_prog': acc_prog,
#             'avg_acc': (acc_inst + acc_prog) / 2
#         }
        
#     return results, le_inst, le_prog, le_cat

# models_data, le_inst, le_prog, le_cat = train_models(df)

# # ==========================================
# # 3. APP INTERFACE
# # ==========================================
# st.title("College Predictor & Model Comparator")

# st.markdown("""
# This tool combines **Data Search** (to see all options) with **ML Prediction** (to compare algorithms).
# """)

# # --- INPUTS ---
# col1, col2 = st.columns([3, 1])
# with col2:
#     if st.button("Reset"):
#         st.query_params.clear()
#         st.rerun()

# rank = st.number_input('Enter your Rank:', min_value=1, step=1)
# category = st.selectbox('Select your Category:', options=['GEN', 'OBC-NCL', 'SC', 'ST', 'EWS'])
# branch = st.text_input('Enter Preferred Branch (Optional):')

# # ==========================================
# # 4. SEARCH TABLE (DATA FILTERING)
# # ==========================================
# st.subheader(" 1. Full Search Results (Data Filtered)")

# # Filter Data
# filtered_df = df[df['Category'] == category]
# filtered_df = filtered_df[filtered_df['Closing Rank'] >= rank]

# if branch:
#     mask = filtered_df['Program'].str.replace(" ", "").str.contains(branch.replace(" ", ""), case=False, na=False)
#     if mask.sum() > 0:
#         filtered_df = filtered_df[mask]
#     else:
#         st.warning(f"Branch '{branch}' not found. Showing all results for this rank/category.")

# filtered_df = filtered_df.sort_values(by='Closing Rank')

# st.write(f"Found **{len(filtered_df)}** options.")
# if len(filtered_df) > 0:
#     st.dataframe(filtered_df[['Institute', 'Program', 'Category', 'Closing Rank']].reset_index(drop=True))
# else:
#     st.info("No colleges found. Try a higher rank (e.g., 50,000) or different category.")


# # ==========================================
# # 5. ML COMPARISON SECTION
# # ==========================================
# st.divider()
# st.subheader(" 2. Machine Learning Model Comparison")

# # A. Global Accuracy Comparison
# st.write("### Overall Model Accuracy (on Test Data)")

# acc_data = []
# for name, data in models_data.items():
#     acc_data.append({'Model': name, 'Accuracy': data['avg_acc']})

# chart_df = pd.DataFrame(acc_data).set_index('Model')
# st.bar_chart(chart_df)

# # B. Specific Predictions for User Input
# st.write("### What do the ML models predict for YOU?")

# if st.button("Compare Predictions"):
#     # Prepare input for models
#     # We pass the User Rank directly as the 'Closing Rank' feature for prediction
#     cat_code = le_cat.transform([category])[0]
#     input_features = np.array([[rank, cat_code]])
    
#     prediction_results = []
    
#     for name, data in models_data.items():
#         # Predict
#         inst_code = data['model_inst'].predict(input_features)[0]
#         prog_code = data['model_prog'].predict(input_features)[0]
        
#         # Decode
#         inst_name = le_inst.inverse_transform([inst_code])[0]
#         prog_name = le_prog.inverse_transform([prog_code])[0]
        
#         prediction_results.append({
#             'Algorithm': name,
#             'Predicted Institute': inst_name,
#             'Predicted Program': prog_name,
#             'Model Accuracy': f"{data['avg_acc']:.2%}"
#         })
    
#     pred_df = pd.DataFrame(prediction_results)
    
#     # Highlight the best model (highest accuracy)
#     # We convert string "XX%" to float XX.0 to compare
#     best_model_idx = pred_df['Model Accuracy'].astype(str).str.rstrip('%').astype(float).idxmax()
    
#     st.dataframe(pred_df, use_container_width=True)
#     st.success(f"**Winner:** The model with the highest overall accuracy is **{pred_df.loc[best_model_idx, 'Algorithm']}**.")
#     st.info(f"Recommendation: {pred_df.loc[best_model_idx, 'Predicted Institute']} - {pred_df.loc[best_model_idx, 'Predicted Program']}")

# #-------knn,dt,rf,lr
# import streamlit as st
# import pandas as pd
# import numpy as np
# from sklearn.model_selection import train_test_split
# from sklearn.preprocessing import LabelEncoder
# from sklearn.neighbors import KNeighborsClassifier
# from sklearn.tree import DecisionTreeClassifier
# from sklearn.ensemble import RandomForestClassifier
# from sklearn.linear_model import LinearRegression
# from sklearn.metrics import accuracy_score # Needed for custom LR accuracy calc

# # ==========================================
# # 1. DATA GENERATION (Simulated Data)
# # ==========================================
# @st.cache_data
# def load_data():
#     np.random.seed(42)
#     n_samples = 5000 
    
#     institutes = [
#         'IIT Madras', 'IIT Bombay', 'IIT Delhi', 'IIT Kanpur', 'IIT Kharagpur', 
#         'IIT Roorkee', 'IIT Guwahati', 'IIT Hyderabad', 'IIT Indore', 'IIT BHU',
#         'NIT Trichy', 'NIT Warangal', 'NIT Surathkal', 'NIT Allahabad', 'NIT Jaipur',
#         'NIT Calicut', 'NIT Kurukshetra', 'NIT Silchar', 'NIT Durgapur', 'NIT Jamshedpur'
#     ]
    
#     programs = [
#         'Computer Science and Engineering', 'Electrical Engineering', 'Mechanical Engineering', 
#         'Civil Engineering', 'Aerospace Engineering', 'Chemical Engineering', 'Metallurgical Engineering',
#         'Biotechnology', 'Engineering Physics', 'Material Science'
#     ]
    
#     categories = ['GEN', 'OBC-NCL', 'SC', 'ST', 'EWS']
#     quotas = ['OS', 'HS', 'AI'] 
    
#     data = []
#     for _ in range(n_samples):
#         inst = np.random.choice(institutes)
#         prog = np.random.choice(programs)
#         cat = np.random.choice(categories)
#         quota = np.random.choice(quotas)
        
#         if 'IIT' in inst:
#             base = 200
#             spread = 40000 
#         else:
#             base = 500
#             spread = 95000
            
#         if cat == 'GEN': factor = 1
#         elif cat == 'EWS': factor = 1.5
#         elif cat == 'OBC-NCL': factor = 2.5
#         elif cat == 'SC': factor = 6
#         else: factor = 10 
        
#         closing_rank = int(base * factor + np.random.randint(0, spread))
#         opening_rank = max(1, closing_rank - np.random.randint(10, 500))
        
#         data.append([inst, prog, cat, quota, opening_rank, closing_rank])

#     columns = ['Institute', 'Program', 'Category', 'Quota', 'Opening Rank', 'Closing Rank']
#     return pd.DataFrame(data, columns=columns)

# df = load_data()

# # ==========================================
# # 2. TRAIN ML MODELS (Cached)
# # ==========================================
# @st.cache_resource
# def train_models(df):
#     # Preprocessing
#     le_inst = LabelEncoder()
#     le_prog = LabelEncoder()
#     le_cat = LabelEncoder()
    
#     df_encoded = df.copy()
#     df_encoded['Institute_C'] = le_inst.fit_transform(df['Institute'])
#     df_encoded['Program_C'] = le_prog.fit_transform(df['Program'])
#     df_encoded['Category_C'] = le_cat.fit_transform(df['Category'])
    
#     X = df_encoded[['Closing Rank', 'Category_C']] 
#     y_inst = df_encoded['Institute_C']
#     y_prog = df_encoded['Program_C']
    
#     X_train, X_test, y_i_train, y_i_test, y_p_train, y_p_test = train_test_split(
#         X, y_inst, y_prog, test_size=0.2, random_state=42
#     )
    
#     models = {
#         'Decision Tree': DecisionTreeClassifier(random_state=42),
#         'Random Forest': RandomForestClassifier(n_estimators=100, random_state=42),
#         'K-Nearest Neighbors (KNN)': KNeighborsClassifier(n_neighbors=5),
#         'Linear Regression': LinearRegression() # Added Linear Regression
#     }
    
#     results = {}
    
#     for name, model in models.items():
#         # Train Institute Predictor
#         m_inst = model.__class__(**model.get_params())
#         m_inst.fit(X_train, y_i_train)
        
#         # Train Program Predictor
#         m_prog = model.__class__(**model.get_params())
#         m_prog.fit(X_train, y_p_train)
        
#         # --- CALCULATE ACCURACY ---
#         # For Classification models, use .score()
#         # For Linear Regression, we must round predictions then check accuracy
#         if name == 'Linear Regression':
#             # Institute Accuracy
#             y_i_pred = np.round(m_inst.predict(X_test)).astype(int)
#             acc_inst = accuracy_score(y_i_test, y_i_pred)
            
#             # Program Accuracy
#             y_p_pred = np.round(m_prog.predict(X_test)).astype(int)
#             acc_prog = accuracy_score(y_p_test, y_p_pred)
#         else:
#             acc_inst = m_inst.score(X_test, y_i_test)
#             acc_prog = m_prog.score(X_test, y_p_test)
            
#         results[name] = {
#             'model_inst': m_inst,
#             'model_prog': m_prog,
#             'acc_inst': acc_inst,
#             'acc_prog': acc_prog,
#             'avg_acc': (acc_inst + acc_prog) / 2
#         }
        
#     return results, le_inst, le_prog, le_cat

# models_data, le_inst, le_prog, le_cat = train_models(df)

# # ==========================================
# # 3. APP INTERFACE
# # ==========================================
# st.title("College Predictor & Model Comparator")

# st.markdown("""
# This tool compares **Decision Tree**, **Random Forest**, **KNN**, and **Linear Regression**.
# """)

# # --- INPUTS ---
# col1, col2 = st.columns([3, 1])
# with col2:
#     if st.button("Reset"):
#         st.query_params.clear()
#         st.rerun()

# rank = st.number_input('Enter your Rank:', min_value=1, step=1)
# category = st.selectbox('Select your Category:', options=['GEN', 'OBC-NCL', 'SC', 'ST', 'EWS'])
# branch = st.text_input('Enter Preferred Branch (Optional):')

# # ==========================================
# # 4. SEARCH TABLE (DATA FILTERING)
# # ==========================================
# st.subheader("📊 1. Full Search Results (Data Filtered)")

# # Filter Data
# filtered_df = df[df['Category'] == category]
# filtered_df = filtered_df[filtered_df['Closing Rank'] >= rank]

# if branch:
#     mask = filtered_df['Program'].str.replace(" ", "").str.contains(branch.replace(" ", ""), case=False, na=False)
#     if mask.sum() > 0:
#         filtered_df = filtered_df[mask]
#     else:
#         st.warning(f"Branch '{branch}' not found. Showing all results for this rank/category.")

# filtered_df = filtered_df.sort_values(by='Closing Rank')

# st.write(f"Found **{len(filtered_df)}** options.")
# if len(filtered_df) > 0:
#     st.dataframe(filtered_df[['Institute', 'Program', 'Category', 'Closing Rank']].reset_index(drop=True))
# else:
#     st.info("No colleges found. Try a higher rank (e.g., 50,000) or different category.")


# # ==========================================
# # 5. ML COMPARISON SECTION
# # ==========================================
# st.divider()
# st.subheader("🤖 2. Machine Learning Model Comparison")

# # A. Global Accuracy Comparison
# st.write("### Overall Model Accuracy (on Test Data)")

# acc_data = []
# for name, data in models_data.items():
#     acc_data.append({'Model': name, 'Accuracy': data['avg_acc']})

# chart_df = pd.DataFrame(acc_data).set_index('Model')
# st.bar_chart(chart_df)

# # B. Specific Predictions for User Input
# st.write("### What do the ML models predict for YOU?")

# if st.button("Compare Predictions"):
#     cat_code = le_cat.transform([category])[0]
#     input_features = np.array([[rank, cat_code]])
    
#     prediction_results = []
    
#     for name, data in models_data.items():
#         # --- PREDICT ---
#         # For Linear Regression, we must round the result
#         if name == 'Linear Regression':
#             inst_code = int(round(data['model_inst'].predict(input_features)[0]))
#             prog_code = int(round(data['model_prog'].predict(input_features)[0]))
#         else:
#             inst_code = data['model_inst'].predict(input_features)[0]
#             prog_code = data['model_prog'].predict(input_features)[0]
        
#         # --- DECODE ---
#         inst_name = le_inst.inverse_transform([inst_code])[0]
#         prog_name = le_prog.inverse_transform([prog_code])[0]
        
#         prediction_results.append({
#             'Algorithm': name,
#             'Predicted Institute': inst_name,
#             'Predicted Program': prog_name,
#             'Model Accuracy': f"{data['avg_acc']:.2%}"
#         })
    
#     pred_df = pd.DataFrame(prediction_results)
#     best_model_idx = pred_df['Model Accuracy'].astype(str).str.rstrip('%').astype(float).idxmax()
    

    
#     st.dataframe(pred_df, use_container_width=True)
#     st.success(f"**Winner:** The model with the highest overall accuracy is **{pred_df.loc[best_model_idx, 'Algorithm']}**.")
#     st.info(f"Recommendation: {pred_df.loc[best_model_idx, 'Predicted Institute']} - {pred_df.loc[best_model_idx, 'Predicted Program']}")
















#------------------------------good but ai recommendations  is not  well
# import streamlit as st
# import pandas as pd
# import numpy as np
# import matplotlib.pyplot as plt
# from sklearn.model_selection import train_test_split
# from sklearn.preprocessing import LabelEncoder
# from sklearn.neighbors import KNeighborsClassifier
# from sklearn.tree import DecisionTreeClassifier
# from sklearn.ensemble import RandomForestClassifier
# from sklearn.linear_model import LinearRegression
# from sklearn.metrics import (
#     accuracy_score, 
#     precision_score, 
#     mean_squared_error, 
#     recall_score, 
#     f1_score,
#     ConfusionMatrixDisplay
# )

# # ==========================================
# # 1. DATA GENERATION
# # ==========================================
# @st.cache_data
# def load_data():
#     np.random.seed(42)
#     n_samples = 5000 
    
#     institutes = [
#         'IIT Madras', 'IIT Bombay', 'IIT Delhi', 'IIT Kanpur', 'IIT Kharagpur', 
#         'IIT Roorkee', 'IIT Guwahati', 'IIT Hyderabad', 'IIT Indore', 'IIT BHU',
#         'NIT Trichy', 'NIT Warangal', 'NIT Surathkal', 'NIT Allahabad', 'NIT Jaipur',
#         'NIT Calicut', 'NIT Kurukshetra', 'NIT Silchar', 'NIT Durgapur', 'NIT Jamshedpur'
#     ]
    
#     programs = [
#         'Computer Science and Engineering', 'Electrical Engineering', 'Mechanical Engineering', 
#         'Civil Engineering', 'Aerospace Engineering', 'Chemical Engineering', 'Metallurgical Engineering',
#         'Biotechnology', 'Engineering Physics', 'Material Science'
#     ]
    
#     categories = ['GEN', 'OBC-NCL', 'SC', 'ST', 'EWS']
#     quotas = ['OS', 'HS', 'AI'] 
    
#     data = []
#     for _ in range(n_samples):
#         inst = np.random.choice(institutes)
#         prog = np.random.choice(programs)
#         cat = np.random.choice(categories)
#         quota = np.random.choice(quotas)
        
#         if 'IIT' in inst:
#             base = 200
#             spread = 40000 
#         else:
#             base = 500
#             spread = 95000
            
#         if cat == 'GEN': factor = 1
#         elif cat == 'EWS': factor = 1.5
#         elif cat == 'OBC-NCL': factor = 2.5
#         elif cat == 'SC': factor = 6
#         else: factor = 10 
        
#         closing_rank = int(base * factor + np.random.randint(0, spread))
#         opening_rank = max(1, closing_rank - np.random.randint(10, 500))
        
#         data.append([inst, prog, cat, quota, opening_rank, closing_rank])

#     columns = ['Institute', 'Program', 'Category', 'Quota', 'Opening Rank', 'Closing Rank']
#     return pd.DataFrame(data, columns=columns)

# df = load_data()

# # ==========================================
# # 2. TRAIN ML MODELS
# # ==========================================
# @st.cache_resource
# def train_models(df):
#     le_inst = LabelEncoder()
#     le_prog = LabelEncoder()
#     le_cat = LabelEncoder()
    
#     df_encoded = df.copy()
#     df_encoded['Institute_C'] = le_inst.fit_transform(df['Institute'])
#     df_encoded['Program_C'] = le_prog.fit_transform(df['Program'])
#     df_encoded['Category_C'] = le_cat.fit_transform(df['Category'])
    
#     X = df_encoded[['Closing Rank', 'Category_C']] 
#     y_inst = df_encoded['Institute_C']
#     y_prog = df_encoded['Program_C']
    
#     X_train, X_test, y_i_train, y_i_test, y_p_train, y_p_test = train_test_split(
#         X, y_inst, y_prog, test_size=0.2, random_state=42
#     )
    
#     models = {
#         'Decision Tree': DecisionTreeClassifier(random_state=42),
#         'Random Forest': RandomForestClassifier(n_estimators=100, random_state=42),
#         'K-Nearest Neighbors (KNN)': KNeighborsClassifier(n_neighbors=5),
#         'Linear Regression': LinearRegression()
#     }
    
#     results = {}
    
#     for name, model in models.items():
#         m_inst = model.__class__(**model.get_params())
#         m_inst.fit(X_train, y_i_train)
        
#         m_prog = model.__class__(**model.get_params())
#         m_prog.fit(X_train, y_p_train)
        
#         if name == 'Linear Regression':
#             y_i_pred = m_inst.predict(X_test)
#             y_p_pred = m_prog.predict(X_test)
            
#             mse_i = mean_squared_error(y_i_test, y_i_pred)
#             mse_p = mean_squared_error(y_p_test, y_p_pred)
#             avg_mse = (mse_i + mse_p) / 2
            
#             y_i_pred_rounded = np.round(y_i_pred).astype(int)
#             y_p_pred_rounded = np.round(y_p_pred).astype(int)
            
#             acc_inst = accuracy_score(y_i_test, y_i_pred_rounded)
#             acc_prog = accuracy_score(y_p_test, y_p_pred_rounded)
#             prec_inst = precision_score(y_i_test, y_i_pred_rounded, average='macro', zero_division=1)
#             prec_prog = precision_score(y_p_test, y_p_pred_rounded, average='macro', zero_division=1)
#             rec_inst = recall_score(y_i_test, y_i_pred_rounded, average='macro', zero_division=1)
#             rec_prog = recall_score(y_p_test, y_p_pred_rounded, average='macro', zero_division=1)
#             f1_inst = f1_score(y_i_test, y_i_pred_rounded, average='macro', zero_division=1)
#             f1_prog = f1_score(y_p_test, y_p_pred_rounded, average='macro', zero_division=1)

#         else:
#             y_i_pred = m_inst.predict(X_test)
#             y_p_pred = m_prog.predict(X_test)
            
#             acc_inst = m_inst.score(X_test, y_i_test)
#             acc_prog = m_prog.score(X_test, y_p_test)
            
#             prec_inst = precision_score(y_i_test, y_i_pred, average='macro', zero_division=1)
#             prec_prog = precision_score(y_p_test, y_p_pred, average='macro', zero_division=1)
            
#             rec_inst = recall_score(y_i_test, y_i_pred, average='macro', zero_division=1)
#             rec_prog = recall_score(y_p_test, y_p_pred, average='macro', zero_division=1)
            
#             f1_inst = f1_score(y_i_test, y_i_pred, average='macro', zero_division=1)
#             f1_prog = f1_score(y_p_test, y_p_pred, average='macro', zero_division=1)
            
#             avg_mse = 0.0

#         results[name] = {
#             'model_inst': m_inst,
#             'model_prog': m_prog,
#             'y_i_test': y_i_test,
#             'y_i_pred': y_i_pred,
#             'X_test': X_test,
#             'le_inst': le_inst,
#             'avg_acc': (acc_inst + acc_prog) / 2,
#             'avg_prec': (prec_inst + prec_prog) / 2,
#             'avg_rec': (rec_inst + rec_prog) / 2,
#             'avg_f1': (f1_inst + f1_prog) / 2,
#             'avg_mse': avg_mse
#         }
        
#     return results, le_inst, le_prog, le_cat

# models_data, le_inst, le_prog, le_cat = train_models(df)

# # ==========================================
# # 3. APP INTERFACE
# # ==========================================
# st.title("College Predictor & Model Evaluator")

# col1, col2 = st.columns([3, 1])
# with col2:
#     if st.button("Reset"):
#         st.query_params.clear()
#         st.rerun()

# rank = st.number_input('Enter your Rank:', min_value=1, step=1)
# category = st.selectbox('Select your Category:', options=['GEN', 'OBC-NCL', 'SC', 'ST', 'EWS'])
# branch = st.text_input('Enter Preferred Branch (Optional):')

# # ==========================================
# # 4. SEARCH TABLE
# # ==========================================
# st.subheader("📊 1. Full Search Results")

# filtered_df = df[df['Category'] == category]
# filtered_df = filtered_df[filtered_df['Closing Rank'] >= rank]

# if branch:
#     mask = filtered_df['Program'].str.replace(" ", "").str.contains(branch.replace(" ", ""), case=False, na=False)
#     if mask.sum() > 0:
#         filtered_df = filtered_df[mask]
#     else:
#         st.warning(f"Branch '{branch}' not found. Showing all results.")

# filtered_df = filtered_df.sort_values(by='Closing Rank')
# st.write(f"Found **{len(filtered_df)}** options.")

# if len(filtered_df) > 0:
#     st.dataframe(filtered_df[['Institute', 'Program', 'Category', 'Closing Rank']].reset_index(drop=True))
# else:
#     st.info("No colleges found. Try a higher rank.")

# # ==========================================
# # 5. EVALUATION METRICS
# # ==========================================
# st.divider()
# st.subheader("📉 2. Evaluation Metrics Matrix")

# eval_data = []
# for name, data in models_data.items():
#     eval_data.append({
#         'Algorithm': name,
#         'Accuracy': f"{data['avg_acc']:.2%}",
#         'Precision': f"{data['avg_prec']:.2f}",
#         'Recall': f"{data['avg_rec']:.2f}",
#         'F1-Score': f"{data['avg_f1']:.2f}",
#         'MSE': f"{data['avg_mse']:.2f}" if data['avg_mse'] > 0 else "N/A"
#     })

# eval_df = pd.DataFrame(eval_data)
# st.dataframe(eval_df, use_container_width=True)

# # ==========================================
# # 6. CONFUSION MATRIX
# # ==========================================
# st.subheader("🔢 3. Confusion Matrix Analysis")
# st.caption("Visualizing actual vs. predicted institutes.")

# model_names = list(models_data.keys())
# selected_model = st.selectbox("Select Model:", model_names, index=1)

# if st.button("Show Confusion Matrix"):
#     data = models_data[selected_model]
#     fig, ax = plt.subplots(figsize=(10, 8))
    
#     display = ConfusionMatrixDisplay.from_estimator(
#         data['model_inst'], 
#         data['X_test'], 
#         data['y_i_test'],
#         xticks_rotation='vertical',
#         cmap=plt.cm.Blues,
#         ax=ax
#     )
#     ax.set_title(f"Confusion Matrix: {selected_model}")
#     st.pyplot(fig)

# # ==========================================
# # 7. VISUALIZATION
# # ==========================================
# st.subheader("🤖 4. Model Accuracy Comparison")

# acc_data = []
# for name, data in models_data.items():
#     acc_data.append({'Model': name, 'Accuracy': data['avg_acc']})

# chart_df = pd.DataFrame(acc_data).set_index('Model')
# st.bar_chart(chart_df)

# # ==========================================
# # 8. PREDICTION
# # ==========================================
# st.write("### Predictions for YOUR Rank")

# if st.button("Compare Predictions"):
#     cat_code = le_cat.transform([category])[0]
#     input_features = np.array([[rank, cat_code]])
    
#     prediction_results = []
    
#     for name, data in models_data.items():
#         if name == 'Linear Regression':
#             inst_code = int(round(data['model_inst'].predict(input_features)[0]))
#             prog_code = int(round(data['model_prog'].predict(input_features)[0]))
#         else:
#             inst_code = data['model_inst'].predict(input_features)[0]
#             prog_code = data['model_prog'].predict(input_features)[0]
        
#         inst_name = le_inst.inverse_transform([inst_code])[0]
#         prog_name = le_prog.inverse_transform([prog_code])[0]
        
#         prediction_results.append({
#             'Algorithm': name,
#             'Predicted Institute': inst_name,
#             'Predicted Program': prog_name,
#             'Accuracy': f"{data['avg_acc']:.2%}"
#         })
    
#     pred_df = pd.DataFrame(prediction_results)
#     best_model_idx = pred_df['Accuracy'].astype(str).str.rstrip('%').astype(float).idxmax()
    
#     st.dataframe(pred_df, use_container_width=True)
#     st.success(f"**Winner:** {pred_df.loc[best_model_idx, 'Algorithm']}")
#     st.info(f"Recommendation: {pred_df.loc[best_model_idx, 'Predicted Institute']} - {pred_df.loc[best_model_idx, 'Predicted Program']}")



import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LinearRegression
from sklearn.metrics import (
    accuracy_score, 
    precision_score, 
    mean_squared_error, 
    recall_score, 
    f1_score,
    ConfusionMatrixDisplay
)

# ==========================================
# 1. DATA GENERATION
# ==========================================
@st.cache_data
def load_data():
    np.random.seed(42)
    n_samples = 5000 
    
    institutes = [
        'IIT Madras', 'IIT Bombay', 'IIT Delhi', 'IIT Kanpur', 'IIT Kharagpur', 
        'IIT Roorkee', 'IIT Guwahati', 'IIT Hyderabad', 'IIT Indore', 'IIT BHU',
        'NIT Trichy', 'NIT Warangal', 'NIT Surathkal', 'NIT Allahabad', 'NIT Jaipur',
        'NIT Calicut', 'NIT Kurukshetra', 'NIT Silchar', 'NIT Durgapur', 'NIT Jamshedpur'
    ]
    
    programs = [
        'Computer Science and Engineering', 'Electrical Engineering', 'Mechanical Engineering', 
        'Civil Engineering', 'Aerospace Engineering', 'Chemical Engineering', 'Metallurgical Engineering',
        'Biotechnology', 'Engineering Physics', 'Material Science'
    ]
    
    categories = ['GEN', 'OBC-NCL', 'SC', 'ST', 'EWS']
    quotas = ['OS', 'HS', 'AI'] 
    
    data = []
    for _ in range(n_samples):
        inst = np.random.choice(institutes)
        prog = np.random.choice(programs)
        cat = np.random.choice(categories)
        quota = np.random.choice(quotas)
        
        if 'IIT' in inst:
            base = 200
            spread = 40000 
        else:
            base = 500
            spread = 95000
            
        if cat == 'GEN': factor = 1
        elif cat == 'EWS': factor = 1.5
        elif cat == 'OBC-NCL': factor = 2.5
        elif cat == 'SC': factor = 6
        else: factor = 10 
        
        closing_rank = int(base * factor + np.random.randint(0, spread))
        opening_rank = max(1, closing_rank - np.random.randint(10, 500))
        
        data.append([inst, prog, cat, quota, opening_rank, closing_rank])

    columns = ['Institute', 'Program', 'Category', 'Quota', 'Opening Rank', 'Closing Rank']
    return pd.DataFrame(data, columns=columns)

df = load_data()

# ==========================================
# 2. TRAIN ML MODELS (Updated for Branch Preference)
# ==========================================
@st.cache_resource
def train_models(df):
    le_inst = LabelEncoder()
    le_prog = LabelEncoder()
    le_cat = LabelEncoder()
    
    df_encoded = df.copy()
    df_encoded['Institute_C'] = le_inst.fit_transform(df['Institute'])
    df_encoded['Program_C'] = le_prog.fit_transform(df['Program'])
    df_encoded['Category_C'] = le_cat.fit_transform(df['Category'])
    
    # --- MODELS SET 1: General Prediction (Rank + Cat -> Inst + Prog) ---
    X = df_encoded[['Closing Rank', 'Category_C']] 
    y_inst = df_encoded['Institute_C']
    y_prog = df_encoded['Program_C']
    
    X_train, X_test, y_i_train, y_i_test, y_p_train, y_p_test = train_test_split(
        X, y_inst, y_prog, test_size=0.2, random_state=42
    )
    
    # --- MODELS SET 2: Branch-Specific Prediction (Rank + Cat + Prog -> Inst) ---
    # Here, Program is an INPUT because the user specifies their preference
    X_spec = df_encoded[['Closing Rank', 'Category_C', 'Program_C']]
    y_spec_inst = df_encoded['Institute_C']
    
    X_spec_train, X_spec_test, y_si_train, y_si_test = train_test_split(
        X_spec, y_spec_inst, test_size=0.2, random_state=42
    )
    
    models = {
        'Decision Tree': DecisionTreeClassifier(random_state=42),
        'Random Forest': RandomForestClassifier(n_estimators=100, random_state=42),
        'K-Nearest Neighbors (KNN)': KNeighborsClassifier(n_neighbors=5),
        'Linear Regression': LinearRegression()
    }
    
    results = {}
    
    for name, model in models.items():
        # --- TRAINING SET 1 (General) ---
        m_inst = model.__class__(**model.get_params())
        m_inst.fit(X_train, y_i_train)
        
        m_prog = model.__class__(**model.get_params())
        m_prog.fit(X_train, y_p_train)
        
        # --- TRAINING SET 2 (Specific) ---
        m_spec_inst = model.__class__(**model.get_params())
        m_spec_inst.fit(X_spec_train, y_si_train)
        
        # --- METRICS CALCULATION (Based on Set 1 for consistency) ---
        if name == 'Linear Regression':
            y_i_pred = m_inst.predict(X_test)
            y_p_pred = m_prog.predict(X_test)
            
            mse_i = mean_squared_error(y_i_test, y_i_pred)
            mse_p = mean_squared_error(y_p_test, y_p_pred)
            avg_mse = (mse_i + mse_p) / 2
            
            y_i_pred_rounded = np.round(y_i_pred).astype(int)
            y_p_pred_rounded = np.round(y_p_pred).astype(int)
            
            acc_inst = accuracy_score(y_i_test, y_i_pred_rounded)
            acc_prog = accuracy_score(y_p_test, y_p_pred_rounded)
            prec_inst = precision_score(y_i_test, y_i_pred_rounded, average='macro', zero_division=1)
            prec_prog = precision_score(y_p_test, y_p_pred_rounded, average='macro', zero_division=1)
            rec_inst = recall_score(y_i_test, y_i_pred_rounded, average='macro', zero_division=1)
            rec_prog = recall_score(y_p_test, y_p_pred_rounded, average='macro', zero_division=1)
            f1_inst = f1_score(y_i_test, y_i_pred_rounded, average='macro', zero_division=1)
            f1_prog = f1_score(y_p_test, y_p_pred_rounded, average='macro', zero_division=1)

        else:
            y_i_pred = m_inst.predict(X_test)
            y_p_pred = m_prog.predict(X_test)
            
            acc_inst = m_inst.score(X_test, y_i_test)
            acc_prog = m_prog.score(X_test, y_p_test)
            
            prec_inst = precision_score(y_i_test, y_i_pred, average='macro', zero_division=1)
            prec_prog = precision_score(y_p_test, y_p_pred, average='macro', zero_division=1)
            
            rec_inst = recall_score(y_i_test, y_i_pred, average='macro', zero_division=1)
            rec_prog = recall_score(y_p_test, y_p_pred, average='macro', zero_division=1)
            
            f1_inst = f1_score(y_i_test, y_i_pred, average='macro', zero_division=1)
            f1_prog = f1_score(y_p_test, y_p_pred, average='macro', zero_division=1)
            
            avg_mse = 0.0

        results[name] = {
            'model_inst': m_inst,
            'model_prog': m_prog,
            'model_spec_inst': m_spec_inst, # NEW: Store specific model
            'y_i_test': y_i_test,
            'y_i_pred': y_i_pred,
            'X_test': X_test,
            'le_inst': le_inst,
            'avg_acc': (acc_inst + acc_prog) / 2,
            'avg_prec': (prec_inst + prec_prog) / 2,
            'avg_rec': (rec_inst + rec_prog) / 2,
            'avg_f1': (f1_inst + f1_prog) / 2,
            'avg_mse': avg_mse
        }
        
    return results, le_inst, le_prog, le_cat

models_data, le_inst, le_prog, le_cat = train_models(df)

# ==========================================
# 3. APP INTERFACE
# ==========================================
st.title("College Predictor & Model Evaluator")

col1, col2 = st.columns([3, 1])
with col2:
    if st.button("Reset"):
        st.query_params.clear()
        st.rerun()

rank = st.number_input('Enter your Rank:', min_value=1, step=1)
category = st.selectbox('Select your Category:', options=['GEN', 'OBC-NCL', 'SC', 'ST', 'EWS'])
branch = st.text_input('Enter Preferred Branch (Optional - e.g., Computer, Mechanical, Civil):')

# ==========================================
# 4. SEARCH TABLE
# =========================================
st.subheader(" 1. Full Search Results")

filtered_df = df[df['Category'] == category]
filtered_df = filtered_df[filtered_df['Closing Rank'] >= rank]

if branch:
    mask = filtered_df['Program'].str.replace(" ", "").str.contains(branch.replace(" ", ""), case=False, na=False)
    if mask.sum() > 0:
        filtered_df = filtered_df[mask]
    else:
        st.warning(f"Branch '{branch}' not found. Showing all results.")

filtered_df = filtered_df.sort_values(by='Closing Rank')
st.write(f"Found **{len(filtered_df)}** options.")

if len(filtered_df) > 0:
    st.dataframe(filtered_df[['Institute', 'Program', 'Category', 'Closing Rank']].reset_index(drop=True))
else:
    st.info("No colleges found. Try a higher rank.")

# ==========================================
# 5. EVALUATION METRICS
# ==========================================
st.divider()
st.subheader(" 2. Evaluation Metrics Matrix")

eval_data = []
for name, data in models_data.items():
    eval_data.append({
        'Algorithm': name,
        'Accuracy': f"{data['avg_acc']:.2%}",
        'Precision': f"{data['avg_prec']:.2f}",
        'Recall': f"{data['avg_rec']:.2f}",
        'F1-Score': f"{data['avg_f1']:.2f}",
    #    'MSE': f"{data['avg_mse']:.2f}" if data['avg_mse'] > 0 else "N/A"
    })

eval_df = pd.DataFrame(eval_data)
st.dataframe(eval_df, use_container_width=True)

# ==========================================
# 6. CONFUSION MATRIX
# ==========================================
st.subheader(" 3. Confusion Matrix Analysis")
st.caption("Visualizing actual vs. predicted institutes.")

model_names = list(models_data.keys())
selected_model = st.selectbox("Select Model:", model_names, index=1)

if st.button("Show Confusion Matrix"):
    data = models_data[selected_model]
    fig, ax = plt.subplots(figsize=(10, 8))
    
    display = ConfusionMatrixDisplay.from_estimator(
        data['model_inst'], 
        data['X_test'], 
        data['y_i_test'],
        xticks_rotation='vertical',
        cmap=plt.cm.Blues,
        ax=ax
    )
    ax.set_title(f"Confusion Matrix: {selected_model}")
    st.pyplot(fig)

# ==========================================
# 7. VISUALIZATION
# ==========================================
st.subheader(" 4. Model Accuracy Comparison")

acc_data = []
for name, data in models_data.items():
    acc_data.append({'Model': name, 'Accuracy': data['avg_acc']})

chart_df = pd.DataFrame(acc_data).set_index('Model')
st.bar_chart(chart_df)

# ==========================================
# 8. PREDICTION (UPDATED LOGIC)
# ==========================================
st.write("### Predictions for YOUR Rank")

if st.button("Compare Predictions"):
    cat_code = le_cat.transform([category])[0]
    
    # Determine if we should use Specific (Branch) or General models
    use_specific = False
    prog_code_for_pred = 0
    
    if branch:
        # Attempt to find a matching program in the label encoder
        # Filter available programs
        available_progs = le_prog.classes_
        # Find first match
        matches = [p for p in available_progs if branch.lower() in p.lower()]
        
        if len(matches) > 0:
            # Use the first match (e.g. "Computer Science")
            selected_prog = matches[0]
            prog_code_for_pred = le_prog.transform([selected_prog])[0]
            use_specific = True
            st.info(f"Branch preference detected: **{selected_prog}**. Searching for best institute.")
        else:
            st.warning(f"Branch '{branch}' not recognized. Using general prediction instead.")
    
    prediction_results = []
    
    for name, data in models_data.items():
        if use_specific:
            # PREDICT USING SPECIFIC MODEL (Rank + Cat + Branch -> Institute)
            input_features = np.array([[rank, cat_code, prog_code_for_pred]])
            
            if name == 'Linear Regression':
                inst_code = int(round(data['model_spec_inst'].predict(input_features)[0]))
            else:
                inst_code = data['model_spec_inst'].predict(input_features)[0]
            
            # Decode
            inst_name = le_inst.inverse_transform([inst_code])[0]
            # Program is fixed by user
            prog_name = matches[0] 
            
        else:
            # PREDICT USING GENERAL MODEL (Rank + Cat -> Inst + Prog)
            input_features = np.array([[rank, cat_code]])
            
            if name == 'Linear Regression':
                inst_code = int(round(data['model_inst'].predict(input_features)[0]))
                prog_code = int(round(data['model_prog'].predict(input_features)[0]))
            else:
                inst_code = data['model_inst'].predict(input_features)[0]
                prog_code = data['model_prog'].predict(input_features)[0]
            
            inst_name = le_inst.inverse_transform([inst_code])[0]
            prog_name = le_prog.inverse_transform([prog_code])[0]
        
        prediction_results.append({
            'Algorithm': name,
            'Predicted Institute': inst_name,
            'Predicted Program': prog_name,
            'Accuracy': f"{data['avg_acc']:.2%}"
        })
    
    pred_df = pd.DataFrame(prediction_results)
    best_model_idx = pred_df['Accuracy'].astype(str).str.rstrip('%').astype(float).idxmax()
    
    st.dataframe(pred_df, use_container_width=True)
    st.success(f"**Winner: The model with the highest overall accuracy is:** {pred_df.loc[best_model_idx, 'Algorithm']}")
    st.info(f"Recommendation: {pred_df.loc[best_model_idx, 'Predicted Institute']} - {pred_df.loc[best_model_idx, 'Predicted Program']}")
    st.divider()
    st.write("")
    st.success("✨ **All the best for your future and college admissions!**  ✨")
    st.success("    You've put in the work; now let your knowledge shine. Good luck!")
    st.caption("We hope you get into your dream institute!")

