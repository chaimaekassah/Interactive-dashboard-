import os
import pandas as pd
import csv

# 📁 Dossier racine contenant les campagnes
root_dir = r"C:\Users\HP\Desktop\Alten stage 1\simulated_data1\simulated_data"
output_file = "merged_analysis_data.csv"

dataframes = []

for campaign_name in os.listdir(root_dir):
    campaign_path = os.path.join(root_dir, campaign_name)
    if os.path.isdir(campaign_path):
        for ecu_name in os.listdir(campaign_path):
            ecu_path = os.path.join(campaign_path, ecu_name)
            if os.path.isdir(ecu_path):
                for file_name in os.listdir(ecu_path):
                    if file_name.endswith(".csv"):
                        file_path = os.path.join(ecu_path, file_name)
                        try:
                            # 🔍 Détection du délimiteur automatiquement
                            with open(file_path, 'r', encoding='utf-8') as f:
                                sample = f.read(1024)
                                f.seek(0)
                                dialect = csv.Sniffer().sniff(sample)
                                delimiter = dialect.delimiter
                                print(f"📎 {file_name} → Délimiteur : '{delimiter}'")

                            # 📥 Lecture du CSV avec le bon séparateur
                            df = pd.read_csv(file_path, delimiter=delimiter, on_bad_lines='skip', engine='python')
                            # extract Data_Model and References_Pattern (HW,SW,DOTE,CAL)
 
                            # ✅ Ajout des colonnes à la fin
                            df["Campaign name"] = campaign_name
                            df["ECU"] = ecu_name

                            dataframes.append(df)
                            print(f"✅ Fichier chargé : {file_name} | Campagne : {campaign_name} | ECU : {ecu_name}")

                        except Exception as e:
                            print(f"❌ Erreur : {file_path} | {e}")

# 📦 Fusion et export
if dataframes:
    merged_df = pd.concat(dataframes, ignore_index=True)
    merged_df.to_csv(output_file, index=False)
    print(f"\n✅ Fichier fusionné : {output_file}")
else:
    print("⚠️ Aucun fichier CSV traité.")



df_ = pd.read_csv("C:\\Users\\HP\\Desktop\\Alten stage 1\\python_powerbi\\merged_analysis_data.csv", on_bad_lines='skip', engine='python')
print(df_)
print(df_["VIN"])