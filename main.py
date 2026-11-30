import pandas as pd
from audio import create_audio, play_audio

df = pd.read_csv("ocenki.csv")
print(f"Заредени ученици: {len(df)}")

predmeti = ["Математика", "БЕЛ", "Програмиране"]
df["Успех"] = df[predmeti].mean(axis=1)

for _, row in df.iterrows():
    print(f"{row['Клас']} - {row['Име']}: {row['Успех']:.2f}")

max_uspeh = df["Успех"].max()
otlichnici = df[df["Успех"] == max_uspeh]

print(f"\nНай-висок среден успех: {max_uspeh:.2f}")
for _, row in otlichnici.iterrows():
    print(f"{row['Клас']} - {row['Име']}")

imena = otlichnici["Име"].tolist()
if imena:
    audio_path = create_audio(imena)
    play_audio(audio_path)
