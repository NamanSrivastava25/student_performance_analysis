import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_excel("student_marks.xlsx", sheet_name="Marks_Report", skiprows=2)
df = df.dropna(subset=["Name"])
df = df[df["Name"] != "Class Average"].copy()

subjects = ["Maths", "Science", "English"]
df[subjects] = df[subjects].apply(pd.to_numeric, errors="coerce").fillna(0)

df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = (df["Total"] / (len(subjects) * 100)) * 100
df["Status"] = df[subjects].min(axis=1).apply(lambda x: "Pass" if x >= 33 else "Fail")

def get_grade(row):
    if row["Status"] == "Fail":
        return "F"
    if row["Percentage"] >= 85:
        return "A"
    if row["Percentage"] >= 70:
        return "B"
    if row["Percentage"] >= 50:
        return "C"
    return "D"

df["Grade"] = df.apply(get_grade, axis=1)
df_sorted = df.sort_values("Percentage", ascending=False)

# Save clean summary report
df_sorted[["Roll_No", "Name", "Maths", "Science", "English", "Total", "Percentage", "Status", "Grade"]].to_excel(
    "final_report.xlsx", index=False
)

# Save subject average chart
ax = df[subjects].mean().plot(kind="bar", figsize=(6, 4), color=["#243B53", "#334E68", "#52606D"])
ax.set_title("Subject-Wise Class Average")
ax.set_ylabel("Average Marks")
ax.set_ylim(0, 100)
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("subject_avg.png", dpi=150)
plt.close()

print("Saved: final_report.xlsx and subject_avg.png")
print("Topper:", df_sorted.iloc[0]["Name"], f"({df_sorted.iloc[0]['Percentage']:.1f}%)")
print("Pass/Fail:", (df["Status"] == "Pass").sum(), "Pass /", (df["Status"] == "Fail").sum(), "Fail")